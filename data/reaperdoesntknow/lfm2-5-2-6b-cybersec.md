# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow. Se presenta como un checkpoint orientado a instrucciones de ciberseguridad en ingles, asociado en sus metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. El repositorio distribuye tanto pesos en formato Transformers/Safetensors como exportaciones GGUF, lo que facilita su uso en distintos runtimes de inferencia.

El modelo conserva la arquitectura y el tamano del base: 2.697.198.592 parametros totales (aproximadamente 2,6 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local. La model card lo describe explicitamente como una release de investigacion y no publica resultados de benchmarks, comparaciones con baseline ni evaluaciones de seguridad, por lo que cualquier afirmacion sobre mejora en ciberseguridad carece de evidencia documentada en el propio repositorio.

Su relevancia actual es doble: por un lado, ofrece un punto de partida practico para experimentar con ajuste fino de instrucciones en un dominio sensible como la ciberseguridad; por otro, sirve como ejemplo de release que declara honestamente la ausencia de evaluacion formal. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF lo hacen facilmente desplegable en entornos locales, aunque su uso en produccion requiere validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI), transformer; detalles internos no disponibles |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bloque bitsandbytes 4-bit en la configuracion Transformers |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-2.6B, un checkpoint de la familia LFM2 de LiquidAI. La informacion disponible no detalla la arquitectura interna del base (tipo de atencion, capas, uso de modulos recurrentes o hibridos), por lo que este apartado queda limitado a lo declarado en la model card. El ajuste fino se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, orientado a instrucciones de ciberseguridad, y se realizo presumiblemente con herramientas de la familia Unsloth, segun la etiqueta `unsloth` del repositorio.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de RLHF/DPO, hiperparametros completos, criterios de seleccion de checkpoint ni comprobaciones de contaminacion. La model card reconoce explicitamente esta ausencia y enumera la evidencia que faltaria para sostener una afirmacion fuerte de mejora en ciberseguridad: split de test retenido, baseline del modelo base sin modificar, benchmarks nombrados, harness reproducible con semillas y hashes de revision, y evaluacion de seguridad, mal uso y alucinacion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida en el repositorio.
- Respuestas a instrucciones tecnicas, presumiblemente orientadas a tematicas de ciberseguridad por el dataset de ajuste, aunque sin evaluacion publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en multiples runtimes: Transformers, llama.cpp y Ollama mediante los GGUF exportados.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: el modelo sirve como sujeto de estudio para comparar cualitativamente sus respuestas frente al base sin ajustar, tal como sugiere la propia model card.
- Evaluacion de harnesses de inferencia: al incluir formatos Transformers y GGUF (F16, Q8_0, Q4_K_M), permite probar pipelines de evaluacion y comparar el comportamiento entre cuantizaciones en un mismo repositorio.
- Desarrollo de runtimes locales: su tamano de 2,6 mil millones de parametros y las exportaciones GGUF facilitan pruebas con llama.cpp y Ollama en maquinas de consumo, usando `llama-cli` con `--jinja` o `ollama run` sobre el tag Q4_K_M.
- Comparacion de formatos y cuantizaciones: util para medir diferencias de calidad y latencia entre el checkpoint Transformers (con bloque bitsandbytes 4-bit) y las versiones GGUF, documentando discrepancias.
- Educacion y divulgacion tecnica: generacion de explicaciones en ingles sobre conceptos como defensa en profundidad, siempre con revision humana y sin ejecutar comandos generados sin aislamiento.
- Prototipado de asistentes de consulta interna: como borrador para experimentar con respuestas a preguntas tecnicas de seguridad en entornos controlados, nunca como base unica para decisiones de respuesta a incidentes o divulgacion de vulnerabilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no publica resultados de benchmark, comparacion con baseline ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa por tamano, un checkpoint de 2,6 mil millones de parametros en F16 ronda los 5-6 GB, en Q8_0 alrededor de 3 GB y en Q4_K_M en torno a 1,5-2 GB, sin contar overhead de contexto y runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo modernas; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6-8 GB de VRAM o mas para F16, y en configuraciones mas modestas con Q4_K_M; sin confirmacion oficial.
- Opciones de despliegue: Transformers (con `device_map="auto"` y bloque bitsandbytes 4-bit), llama.cpp (`llama-cli` con `--jinja`) y Ollama (`ollama run hf.co/...:Q4_K_M`). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | 2,697 M | no disponible | Apache-2.0 | safetensors, GGUF | Ajuste de dominio sin benchmarks publicados |
| LiquidAI/LFM2.5-2.6B | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Modelo base sin ajustar; referencia natural de comparacion |
| Otras alternativas de ~2-3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La unica comparacion con respaldo documental es frente al modelo base LiquidAI/LFM2.5-2.6B, que la propia model card propone como baseline. No se aportan datos de rendimiento comparado con terceros modelos.

## Limitaciones y advertencias

- Ausencia total de benchmarks, evaluacion de seguridad y comparacion con baseline; la mejora en ciberseguridad no esta establecida.
- Riesgo elevado de alucinacion e instrucciones incorrectas, desactualizadas o inseguras, segun advierte la propia model card.
- Material de ciberseguridad de doble uso: puede generar contenido danino si se usa sin control.
- No se documentan preprocesado, comprobaciones de contaminacion, hiperparametros completos ni criterios de seleccion de checkpoint.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint Transformers; los resultados no son intercambiables entre formatos.
- No ejecutar comandos generados sin revision y aislamiento; no usar el modelo como base unica para respuesta a incidentes, divulgacion de vulnerabilidades o control de acceso.
- Idioma limitado al ingles; sin soporte multilingue declarado.
- Licencia Apache-2.0 permite uso comercial, pero la falta de evaluacion de seguridad desaconseja su despliegue en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
