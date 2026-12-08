# sartajbhuvaji/bonsai-distilled-depth0-experts60-500-warmup75-lr1e4-fixedloss-best

## Resumen

bonsai-distilled-depth0-experts60 es un checkpoint experimental publicado por Sartaj Bhuvaji dentro del proyecto bonsai, cuyo objetivo es aplicar la receta de poda estructurada y destilacion de conocimiento Minitron a un modelo de mezcla de expertos (MoE). El modelo parte de Qwen/Qwen3-30B-A3B-Base y elimina 60 de los 128 expertos enrutados por capa, manteniendo las 48 capas de profundidad intactas, lo que reduce el total de parametros de aproximadamente 30,5 mil millones a 16,94 mil millones (55,5% del original).

La motivacion es doble: por un lado, validar si las tecnicas de poda de Minitron, disenadas para transformers densos, funcionan sobre arquitecturas MoE, un eje que los papers originales no cubren; por otro lado, especializar el modelo resultante en autocompletado de codigo TypeScript mediante destilacion contra el profesor sin podar. El resultado es un modelo de generacion de texto con licencia Apache 2.0 que conserva el 79,8% de la precision del modelo base en HumanEval-TS con poco mas de la mitad de los parametros.

El checkpoint es relevante como evidencia empirica de que la poda de expertos es una via viable para comprimir MoE, aunque el propio autor advierte que existe un checkpoint casi identico (depth0/experts64) con tamano y precision practicamente iguales, y recomienda usar ese en su lugar salvo razon especifica. No se trata de un modelo pensado para produccion general, sino de un artefacto de investigacion reproducible dentro de un barrido sistematico de configuraciones de poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas |
| Parametros totales | 16.936.679.424 (~16,94B) |
| Parametros activos | no disponible (heredado de Qwen3-30B-A3B; el autor no publica el recuento activo tras la poda) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una poda estructurada de Qwen3-30B-A3B-Base, un transformer MoE con 48 capas y 128 expertos enrutados por capa. La poda aplicada es de tipo "depth 0, experts 60": no se elimina ninguna capa (se mantienen las 48) y se retiran 60 de los 128 expertos enrutados por capa, conservando 68. Esto deja el recuento total en aproximadamente 16,94 mil millones de parametros, el 55,5% del baseline de unos 30,5 mil millones. La receta sigue el procedimiento Minitron de Muralidharan et al. (2024) y Sreenivas et al. (2024), adaptado a un eje de poda (expertos en MoE) que ninguno de los dos papers originales cubre.

El entrenamiento de recuperacion consistio en un schedule corto de 500 pasos con perdida fija, 75 pasos de warmup y un learning rate pico de 1e-4, destilando contra el profesor sin corregir (uncorrected teacher). El checkpoint publicado es el de mejor validacion, en el paso 49; el autor senala que el checkpoint final sobreajusta (val loss 0.204) y por eso no se usa. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de destilacion ni si hubo fases de RLHF o DPO; dado que el modelo base es la variante Base de Qwen3, no se heredan ajustes de alineamiento conversacional.

## Capacidades

- Generacion de texto autoregresiva y autocompletado de codigo, con especializacion declarada en TypeScript.
- Razonamiento de codigo y completado de funciones en el benchmark HumanEval-TS (suite MultiPL-E de 159 problemas).
- Capacidad conversacional basica heredada de la arquitectura Qwen3 (tag "conversational" en el repo), aunque el modelo base es la variante Base, sin ajuste instructivo especifico.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (no documentadas; el foco declarado es TypeScript).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ajuste por destilacion de conocimiento desde un profesor de mayor capacidad, lo que transfiere parte de la distribucion del modelo original.

## Casos de uso

- Autocompletado de codigo TypeScript en editores: el modelo esta entrenado especificamente para completar codigo TypeScript y puede integrarse como backend de un plugin tipo LSP o extension de IDE, aprovechando su especializacion y su menor huella de parametros frente al Qwen3-30B-A3B original.
- Investigacion sobre poda de MoE: sirve como punto de comparacion reproducible para estudiar como afecta la eliminacion de expertos a la calidad en tareas de codigo, dado que el autor publica el barrido completo en la coleccion bonsai.
- Experimentos de destilacion de conocimiento: util para validar recetas de distillation contra profesores sin podar en arquitecturas MoE, con resultados medibles en HumanEval-TS.
- Generacion de tests unitarios en TypeScript: el modelo puede producir casos de prueba a partir de firmas de funciones, un uso habitual en pipelines de CI que requieren cobertura adicional.
- Prototipado rapido de asistentes de codigo en entornos con presupuesto de GPU limitado: al tener un 44,5% menos parametros que el baseline, reduce los requisitos de VRAM y permite desplegarlo en hardware mas modesto para pruebas internas.
- Benchmarking de tecnicas de compresion: util como baseline comprimido en estudios que comparen poda de expertos frente a poda de profundidad u otras estrategias, ya que el autor ofrece checkpoints con distintas configuraciones (por ejemplo, depth0/experts64).

## Benchmarks y rendimiento

Resultados publicados por el autor en HumanEval-TS (TypeScript MultiPL-E), suite completa de 159 problemas, temperatura 0.2 y top-p 0.95:

| Modelo | pass@1 | Problemas resueltos |
|---|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0.717 | 114/159 |
| bonsai-distilled-depth0-experts60 | 0.572 | 91/159 |

El modelo conserva el 79,8% de la precision del baseline con el 55,5% de sus parametros. No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 34 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 40 GB o superiores (A100 40GB, A100 80GB, H100).
- Cuantizacion: no se publican pesos GGUF ni cuantizaciones oficiales; para desplegar en GPUs de consumo seria necesario cuantizar el modelo (por ejemplo, a 8 bits o 4 bits) con herramientas como llama.cpp o GPTQ/AWQ, lo que reduciria la VRAM a rangos de 18 GB (8 bits) o 9-10 GB (4 bits) aproximadamente, a costa de posible perdida de calidad no medida por el autor.
- GPUs de consumo: en BF16 no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB); en cuantizacion 4 bits podria caber en RTX 4090/3090, pero no hay datos publicados de calidad tras cuantizar.
- Opciones de despliegue: compatible con transformers (libreria declarada) y con endpoints compatibles (tag endpoints_compatible); vLLM, TGI o llama.cpp no estan confirmados en la informacion disponible, aunque la arquitectura qwen3_moe suele estar soportada por vLLM y TGI en versiones recientes.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsai-distilled-depth0-experts60 | ~16,94B | no disponible | 0.572 | Apache 2.0 | Hugging Face (50 descargas) |
| Qwen3-30B-A3B-Base | ~30,5B | no disponible | 0.717 | Apache 2.0 | Hugging Face (modelo base) |
| bonsai-distilled-depth0-experts64 | no disponible (similar) | no disponible | similar segun el autor | Apache 2.0 | Hugging Face (misma coleccion) |

El autor indica que depth0/experts64 tiene tamano y precision casi identicos y recomienda usarlo salvo razon especifica. Frente al Qwen3-30B-A3B-Base, este checkpoint sacrifica unos 14,5 puntos de pass@1 a cambio de reducir un 44,5% los parametros. No se dispone de comparaciones con otros modelos comprimidos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa: 0.572 frente a 0.717 del baseline en HumanEval-TS, es decir, 23 problemas menos resueltos de 159.
- Especializacion estrecha: el modelo esta destilado para TypeScript; su rendimiento en otros lenguajes o tareas generales no esta documentado y probablemente sea inferior al del baseline.
- Checkpoint de investigacion: el autor recomienda explicitamente usar depth0/experts64 en su lugar, lo que sugiere que este checkpoint no es la version preferente del barrido.
- Sobreajuste en el checkpoint final: el autor reporta val loss 0.204 en el paso final, lo que indica riesgo de sobreajuste si se reentrena o se ajusta finamente sin cuidado.
- Sin datos de sesgos, alucinacion o comportamiento multilingue: no hay evaluaciones publicadas; al ser una variante Base sin alineamiento, puede generar contenido no deseado o incorrecto sin filtros.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras la poda, lo que impide planificar usos con ventanas largas.
- Sin cuantizaciones oficiales: desplegar en hardware de consumo requiere cuantizar por cuenta propia, con riesgo de degradacion no medida.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 conviene revisar las condiciones del modelo base y las obligaciones de atribucion.
- Repositorio de codigo privado: el writeup completo y el codigo estan en un repositorio de GitHub privado, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth0-experts60-500-warmup75-lr1e4-fixedloss-best
- Coleccion bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Repositorio de codigo (privado segun la model card): github.com/SartajBhuvaji/bonsai
- Paper Minitron (Muralidharan et al. 2024): no disponible en la informacion proporcionada
- Paper de destilacion relacionado (Sreenivas et al. 2024): no disponible en la informacion proporcionada
