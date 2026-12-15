# staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt

## Resumen

`staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt` es un paquete de pesos cuantizados en formato NVFP4 para el runtime Basalt, derivado de Qwen4-35B-A3B (modelo MoE de 35B parámetros totales y 3B activos). Lo publica el usuario `staridan` como ensamblaje comunitario, no afiliado a Qwen/Alibaba, y su propósito es corregir un fallo conocido del modelo base: la fuga de idioma (language leak), es decir, la aparición de caracteres CJK, kana, hangul o palabras en inglés dentro de respuestas en ruso, alemán, japonés u otros idiomas.

La contribución concreta es que integra en los propios pesos dos LoRA correctivos de la comunidad que hasta ahora no coexistían en un mismo paquete Basalt: el fix multilingüe de LPFchan (rango 37 sobre `lm_head`, que elimina caracteres CJK/kana/hangul) y el fix langleak de Baguvics (rango 16 sobre proyecciones de atención y GDN, que elimina palabras latinas y mezcla de idiomas). Como Basalt no aplica LoRA en tiempo de ejecución, ambos adaptadores deben estar fusionados en las secciones del paquete.

El resultado es un único archivo `.basalt` de 34,4 GB listo para servir, con hashes SHA256 verificados de toda la cadena de procedencia (checkpoint BF16 original, paquete NVFP4 base, adaptadores LoRA). Está pensado para despliegues multilingües en producción donde la fuga de idioma es un defecto bloqueante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con proyecciones de atención lineal GDN) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (secciones `dense_i8` en int8 con escala f32; secciones `head_i8`; tensores `ssm_alpha`/`ssm_beta` en BF16 sin cuantizar) |
| Idiomas soportados | ru, en, uk, de, fr, es, it, pl, hu, el, ar, he, ja, ko, zh, th, hi, vi (18 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete de un solo archivo para runtime Basalt, 34 410 449 077 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. Incluye proyecciones de atención lineal del tipo GDN (Gated Delta Network) junto con atención estándar, lo que explica que uno de los LoRA correctivos actúe precisamente sobre las proyecciones de atención y GDN. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

El paquete de `staridan` no reentrena el modelo: aplica una fusión puntual (merge) de dos adaptadores LoRA sobre las secciones correspondientes del paquete NVFP4 base de `pierpaolo`. El procedimiento se ejecutó en CPU con numpy, sin GPU ni calibración con vLLM: se descargaron 5 shards BF16 del checkpoint original (15,16 GiB), se fusionó cada uno de los 190 módulos objetivo con `W' = W + (α/r)·B·A` en float32 (α = 16, r = 16, escala 1.0) y redondeo a BF16, se aplicó la transformación de disposición GDN específica de Basalt (orden de cabezas tipo GGUF value-head), se cuantizaron los tensores `dense_i8` a int8 con escala `amax/127` y se reescribió el encabezado del paquete de forma atómica. El resto de secciones queda byte a byte idéntico al paquete base.

## Capacidades

- Generación de texto multilingüe en 18 idiomas (ruso, inglés, ucraniano, alemán, francés, español, italiano, polaco, húngaro, griego, árabe, hebreo, japonés, coreano, chino, tailandés, hindi y vietnamita).
- Mitigación de fuga de idioma: elimina caracteres CJK/kana/hangul (fix mlfix sobre `lm_head`) y palabras latinas o mezcla de idiomas (fix langleak sobre atención y GDN) en respuestas no inglesas.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe en ruso, alemán o japonés: el paquete corrige la fuga de caracteres CJK y palabras en inglés que el modelo base produce en aproximadamente 25 de cada 60 respuestas en ruso a temperatura 0.7, por lo que es adecuado para conversaciones de cara al usuario donde una respuesta con ideogramas chinos sería inaceptable.
- Generación de documentación técnica en varios idiomas: al estar fusionados ambos fixes, se pueden producir manuales en español, francés o polaco sin contaminación de términos en inglés no deseados ni caracteres de otros alfabetos.
- Traducción y localización automatizada: el soporte de 18 idiomas y la supresión de mezcla léxica lo hacen utilizable en pipelines de traducción donde la consistencia de idioma es un requisito de calidad.
- Chatbots de soporte interno en empresas con plantillas en Europa del Este: el fix langleak evita que palabras latinas se cuelen en respuestas en ucraniano, húngaro o griego.
- Despliegue en infraestructura con runtime Basalt: al ser un único archivo `.basalt` con los LoRA ya integrados, se elimina la necesidad de cargar adaptadores en tiempo de ejecución o de ejecutar calibración con vLLM.
- Evaluación comparativa de fixes de fuga de idioma: sirve como referencia reproducible (hashes SHA256 de toda la cadena) para medir el efecto combinado de los dos LoRA frente al modelo base o a paquetes con un solo fix.
- Inferencia en memoria reducida: la cuantización NVFP4 (int8 en secciones densas y head) reduce el peso del paquete a 34,4 GB frente a los ~70 GB de un checkpoint BF16 de 35B, lo que facilita el despliegue en GPUs de 48 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una medición cualitativa de la comunidad: aproximadamente 25 de 60 respuestas en ruso a temperatura 0.7 presentaban fuga de idioma en el modelo base, sin cifras posteriores al aplicar los fixes.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 34,4 GB en disco; con overhead de runtime y caché KV, se estima un mínimo de 40-48 GB de VRAM para cargar el modelo completo en NVFP4.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para despliegue completo; no se especifican requisitos oficiales en la información disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 24 GB o menos sin técnicas de offload no documentadas.
- Opciones de despliegue: runtime Basalt (formato nativo `.basalt`, según la librería declarada en el repositorio). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| `staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt` | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Ambos fixes de fuga de idioma fusionados |
| `pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt` | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Solo fix mlfix (CJK/kana/hangul) |
| `jesdga/Qwen4-35B-A3B-Basalt` | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Paquete NVFP4 base sin fixes |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Modelo original, con fuga de idioma documentada |

## Limitaciones y advertencias

- Es una compilación comunitaria no oficial, no afiliada a Qwen/Alibaba; la responsabilidad de la fusión de los LoRA recae en el autor del paquete.
- Los fixes de fuga de idioma son adaptadores de terceros (LPFchan y Baguvics) y su eficacia se ha medido de forma cualitativa por la comunidad, no con benchmarks publicados.
- La fusión se hizo en CPU con numpy y redondeo a BF16 antes de cuantizar a int8; puede introducir pequeñas diferencias numéricas frente al modelo base, aunque el resto de secciones se conserva byte a byte.
- El paquete solo es utilizable con el runtime Basalt; no hay pesos en safetensors ni GGUF en este repositorio.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El número de descargas (32) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; conviene verificar su comportamiento en el caso de uso concreto antes de llevarlo a producción.
- La fecha de creación del repositorio es 2026-12-12, por lo que puede tratarse de un modelo de próxima generación con documentación aún incompleta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete NVFP4 base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Paquete intermedio con mlfix: https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Adaptador mlfix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador langleak: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Issue de fuga de idioma en Qwen4: https://github.com/QwenLM/Qwen4/issues/15
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
