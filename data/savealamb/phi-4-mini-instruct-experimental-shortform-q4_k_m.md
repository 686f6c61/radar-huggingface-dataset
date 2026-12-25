# savealamb/Phi-4-mini-instruct-Experimental-Shortform-Q4_K_M

## Resumen

Phi-4-mini-instruct-Experimental-Shortform-Q4_K_M es un ajuste fino derivado de microsoft/Phi-4-mini-instruct, publicado por el usuario savealamb en formato GGUF cuantizado a Q4_K_M (2,49 GB). El modelo parte de un padre experimental que ya incluía una edición de 65 tensores y añade un adaptador LoRA de rango 16 en la proyección descendente de la última capa feed-forward, fusionado dentro del GGUF. Su objetivo es responder solicitudes cortas: un único valor, una respuesta breve o un objeto JSON compacto.

La relevancia de este modelo reside en que demuestra un ajuste muy quirúrgico: solo se entrenaron 180.224 parámetros con 128 ejemplos sintéticos, y el resultado mejora sustancialmente la adherencia al formato JSON compacto frente al padre experimental (20/20 frente a 0/20 en coincidencia exacta de JSON compacto en la evaluación local del autor). Está pensado para ejecutarse en llama.cpp con decodificación greedy y plantilla de chat embebida.

El modelo tiene 3.836.021.856 parámetros en los tensores de pesos completos y se distribuye bajo licencia MIT, heredada de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Phi-4-mini-instruct, familia phi3 en los tags de llama.cpp) |
| Parametros totales | 3.836.021.856 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en los metadatos del modelo; el ejemplo de uso emplea -c 2048 |
| Tipos de cuantizacion | Q4_K_M (precisión mixta; el resto de 195 tensores mantiene la del padre) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en microsoft/Phi-4-mini-instruct. El padre experimental realizó una edición sobre 65 tensores; Shortform añade un adaptador LoRA de rango 16 en la proyección descendente (down projection) de la última capa feed-forward, con 180.224 parámetros entrenables optimizados con AdamW sobre 128 ejemplos sintéticos que cubren extracción de valores, cálculos sencillos, transformaciones de texto y generación de JSON.

La selección del candidato final se hizo sobre 52 prompts de validación independientes, empleando una lista corta de tokens objetivo y competidores y verificando los finalistas sobre el vocabulario completo tras redondear a Q6_K el tensor actualizado. La configuración elegida usó tasa de aprendizaje 0,00055, 4 épocas y multiplicador de fusión 0,7. El archivo GGUF final aplica Q4_K_M de precisión mixta; los otros 195 tensores, el tokenizador y la plantilla de chat coinciden byte a byte con el modelo padre. El adaptador está fusionado (merged) en el GGUF, por lo que no se requiere cargarlo por separado.

## Capacidades

- Generación de texto breve en inglés, orientada a respuestas de un solo valor o de una línea.
- Generación de objetos JSON compactos sin vallas Markdown (20/20 en la evaluación local del autor).
- Extracción de valores y selección de elementos de una lista.
- Cálculos aritméticos simples (5/15 correctos en la evaluación local del autor).
- Transformaciones de texto sencillas.
- Conversación de un único turno de usuario con plantilla de chat embebida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Rellenado de campos estructurados en pipelines de software: el modelo devuelve JSON compacto con claves y tipos correctos, lo que permite parsear respuestas sin limpiar vallas Markdown.
- Extracción de un valor concreto de una frase corta (por ejemplo, un nombre o una categoría) para normalizar datos de formularios.
- Selección de opciones en clasificadores ligeros: el modelo elige una palabra de una lista corta, útil para enrutamiento simple de peticiones.
- Cálculos aritméticos de un paso en entornos de baja latencia, siempre con validación independiente del resultado.
- Transformaciones de texto acotadas (mayúsculas, extracción de fragmentos) dentro de herramientas CLI.
- Prototipado local en CPU con llama.cpp: el GGUF de 2,49 GB funciona con plantilla embebida y decodificación greedy, adecuado para pruebas de integración en desarrollo.

## Benchmarks y rendimiento

El autor publica una evaluación local en llama.cpp build 12870 sobre Linux CPU, con 60 prompts sintéticos retenidos, un turno de usuario, temperatura 0, semilla 42 y límite de generación de 20 tokens, sin gramática de salida.

| Medida | Experimental (padre) | Shortform |
|---|---:|---:|
| Respuestas exactas (60 prompts) | 20/60 | 44/60 |
| Respuestas simples exactas (40 prompts) | 20/40 | 24/40 |
| Aritmética exacta (subconjunto de 15) | 5/15 | 5/15 |
| JSON compacto exacto (20 prompts) | 0/20 | 20/20 |
| JSON con claves, valores y tipos correctos (ignorando espacios) | 1/20 | 20/20 |
| JSON correcto tras eliminar una valla Markdown | 17/20 | 20/20 |
| Respuestas que alcanzaron el límite de tokens | 5/60 | 1/60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los ejemplos de respuesta muestran que ambos modelos fallan la aritmética (45 en lugar de 55 para 38+17) y la selección de lista (toast en lugar de wine).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF pesa 2,49 GB en Q4_K_M; con caché KV y contexto de 2048 se debe prever algo más de memoria, aunque el autor no da cifras exactas.
- GPU recomendadas: no documentadas; el modelo se evaluó en CPU Linux, lo que indica que es ejecutable sin GPU.
- Cabe en GPU de consumo (por ejemplo, tarjetas con 4 GB o más de VRAM) por el tamaño del archivo, aunque no hay pruebas publicadas.
- Opciones de despliegue: llama.cpp (build 12870 probado), con plantilla de chat embebida; compatible con herramientas que acepten GGUF.
- Latencia y throughput: no disponibles; la evaluación usó generación acotada a 20 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Shortform Q4_K_M) | 3.836.021.856 | No disponible | GGUF Q4_K_M | MIT | Hugging Face |
| savealamb/Phi-4-mini-instruct-Experimental-Q4_K_M | Base equivalente | No disponible | GGUF Q4_K_M | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | No disponible en la información | No disponible | No disponible | MIT | Hugging Face |

El padre experimental obtiene 20/60 en la evaluación local frente a 44/60 de Shortform, con la principal diferencia en formato JSON compacto (0/20 frente a 20/20). No se dispone de datos comparativos adicionales.

## Limitaciones y advertencias

- Los prompts de evaluación son cortos y algunos comparten enunciado con los ejemplos de entrenamiento; los resultados no miden conversaciones largas ni razonamiento general.
- La evaluación no cubre otros idiomas, seguridad ni rendimiento en teléfono.
- La edición experimental de pesos puede afectar a las salvaguardas y a la fiabilidad del modelo.
- Riesgo de alucinación y errores en aritmética: en la evaluación local solo 5 de 15 cálculos fueron correctos.
- Los hechos, cálculos y datos estructurados generados deben validarse de forma independiente antes de usarlos en software.
- Licencia MIT con avisos upstream de Microsoft; no se documentan restricciones comerciales adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Phi-4-mini-instruct-Experimental-Shortform-Q4_K_M
- Modelo padre experimental: https://huggingface.co/savealamb/Phi-4-mini-instruct-Experimental-Q4_K_M/tree/022d349ef63af2c7a60a99f3c752d566b4e973fa
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083
- GGUF del modelo: ./Phi-4-mini-instruct-Experimental-Shortform-Q4_K_M.gguf (2,49 GB)
