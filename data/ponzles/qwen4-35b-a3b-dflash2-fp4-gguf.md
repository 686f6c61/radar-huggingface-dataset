# ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-FP4-GGUF es una cuantización en formato GGUF de un modelo borrador (*draft model*) diseñado para decodificación especulativa sobre la familia Qwen4. Lo publica el usuario ponzles en Hugging Face y deriva del modelo base RadixArk/Qwen4-35B-A3B-Dflash2, que a su vez se apoya en la arquitectura Qwen4 de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B).

El propósito del modelo no es la generación de texto de alta calidad por sí mismo, sino servir como modelo auxiliar ligero que propone tokens candidatos que el modelo principal verifica en paralelo. Este esquema de decodificación especulativa reduce la latencia de inferencia sin degradar la salida del modelo grande, y es especialmente útil en despliegues con llama.cpp o LM Studio, donde el cuantizado FP4 permite cargar el borrador en memoria reducida.

La relevancia actual radica en que la decodificación especulativa se ha consolidado como una de las técnicas más eficaces para acelerar la inferencia de modelos MoE de gran tamaño en hardware de consumo. El repo tiene 1,7 GB y unas 3.520 descargas en el momento de la consulta, lo que indica adopción moderada dentro del ecosistema de herramientas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), según modelo base Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (dato del repo safetensors del cuantizado); modelo base con 35B totales |
| Parametros activos | ~3B (sufijo A3B del modelo base); no confirmado para el borrador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantización FP4 en GGUF de un modelo borrador derivado de RadixArk/Qwen4-35B-A3B-Dflash2. La arquitectura subyacente corresponde a la familia Qwen4 en configuración MoE, con enrutamiento disperso que activa una fracción reducida de parámetros por token. El borrador se emplea en el pipeline de decodificación especulativa: propone secuencias cortas de tokens que el modelo principal valida, aceptando las coincidencias y corrigiendo el resto, lo que amortiza el coste de las pasadas del modelo grande.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detalla la innovación concreta que aporta el sufijo Dflash2 más allá de su rol como borrador especulativo. La cuantización FP4 reduce la huella de memoria a costa de una posible pérdida de precisión en las propuestas, que el verificador del modelo principal mitiga al descartar candidatos incorrectos.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre modelos Qwen4.
- Aceleración de la inferencia del modelo principal sin alterar la distribución de salida verificada.
- Integración con llama.cpp y LM Studio mediante formato GGUF.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Uso como modelo auxiliar en pipelines de generación de texto.
- No está pensado para generación de texto autónoma de alta calidad, visión, audio ni tool calling por sí mismo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Aceleración de inferencia local: cargar el borrador FP4 junto al modelo Qwen4 principal en llama.cpp para reducir la latencia por token en estaciones de trabajo con VRAM limitada.
- Despliegue en LM Studio: usar el GGUF como draft model configurado en el modo de decodificación especulativa de LM Studio, aprovechando su bajo peso (1,7 GB) para no competir por memoria con el modelo grande.
- Servidores de bajo coste: en entornos donde el modelo principal corre en GPU y el borrador en CPU o en una GPU secundaria, el FP4 minimiza el impacto en el presupuesto de memoria.
- Pruebas de latencia en CI: validar en pipelines automatizados que la combinación principal+borrador cumple los objetivos de throughput antes de desplegar en producción.
- Investigación sobre decodificación especulativa: comparar la tasa de aceptación del borrador Dflash2 frente a otras alternativas en la misma familia Qwen4.
- Evaluación de cuantizaciones FP4: medir la degradación de la tasa de aceptación al pasar de precisión completa a FP4 en el borrador.
- Prototipado de asistentes conversacionales: usar el par principal+borrador para chats multi-turno en local con requisitos de latencia ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: ~1,7 GB en FP4 (tamaño del repo GGUF).
- VRAM adicional necesaria para el modelo principal Qwen4-35B-A3B, que domina el consumo total.
- GPU recomendadas para el conjunto: A100 40/80 GB, H100 para producción; RTX 4090 (24 GB) para el modelo principal cuantizado y el borrador en la misma GPU.
- Cabe en GPU de consumo: el borrador sí, en cualquier GPU con 2 GB libres; el modelo principal requiere cuantización agresiva para caber en 24 GB.
- Opciones de despliegue: llama.cpp, LM Studio, y cualquier runtime compatible con GGUF y decodificación especulativa.
- Latencia y throughput: no disponibles; dependen del modelo principal y de la tasa de aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rol |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF | 395M (borrador) | no disponible | Apache 2.0 | GGUF FP4 | Draft model especulativo |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo base del borrador |
| Borradores EAGLE / Medusa para Llama | variable | no disponible | variable | safetensors/GGUF | Alternativas de decodificación especulativa |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un borrador especulativo: no debe usarse como generador de texto autónomo.
- La cuantización FP4 puede reducir la tasa de aceptación del borrador frente a versiones en mayor precisión.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; hereda los del modelo base, no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base RadixArk/Qwen4-35B-A3B-Dflash2 antes de producción.
- El número de parámetros del repo (395M) no coincide con el tamaño nominal del modelo base (35B); corresponde al borrador cuantizado, no al modelo completo.
- No hay información sobre longitud de contexto soportada, lo que impide garantizar su comportamiento en ventanas largas.
- Requiere un runtime con soporte explícito de decodificación especulativa; sin él, el modelo no aporta valor.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
