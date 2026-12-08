# richardyoung/Mistral-Small-Instruct-2409-DiM-heretic

## Resumen

Mistral-Small-Instruct-2409-DiM-heretic es un ajuste fino del modelo Mistral-Small-Instruct-2409 desarrollado por el usuario richardyoung. Se trata de una variante "abliterated" o "decensored", es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de rechazo (refusal directions) para eliminar los comportamientos de negativa aprendidos durante el alineamiento, manteniendo el resto de capacidades del modelo original. El prefijo "DiM" hace referencia a la tecnica de ablacion por direcciones (Directional Ablation Method, segun la nomenclatura del autor), y "heretic" alude al pipeline automatizado de decensurado Heretic.

El modelo parte de la arquitectura Mistral Small de tercera generacion (Mistral-Small-Instruct-2409), un transformer denso de aproximadamente 22.200 millones de parametros con una ventana de contexto de 128.000 tokens y soporte nativo para tool calling y function calling. La relevancia de esta variante radica en que ofrece el mismo rendimiento base que Mistral Small pero sin las capas de rechazo, lo que la hace atractiva para investigacion sobre alineamiento, red teaming y aplicaciones donde los filtros de seguridad del modelo original resultan demasiado restrictivos.

El modelo esta publicado bajo acceso restringido (gated) en Hugging Face, con licencia MRL (Mistral Research License) heredada del modelo base, y esta disponible en formato safetensors compatible con vLLM. Cuenta con muy pocas descargas (38 en el momento de la consulta) y ningun "like", lo que indica que es un experimento de nicho mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral Small v3) |
| Parametros totales | 22.247.282.688 (~22,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion (pesos publicados en safetensors; el modelo base admite FP8, AWQ y GPTQ) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | MRL (Mistral Research License) |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Small-Instruct-2409: un transformer decoder-only denso de 22,2 mil millones de parametros, con atencion por ventanas deslizantes (sliding window attention) combinada con atencion completa en capas alternas, disenado para manejar contextos largos de hasta 128.000 tokens de forma eficiente. El modelo base fue entrenado por Mistral AI con un pipeline que incluye preentrenamiento en un corpus multilingue masivo, ajuste supervisado (SFT) y optimizacion por preferencias (DPO), y posteriormente calibrado para tool calling y function calling nativo.

Sobre esta base, el autor aplica una tecnica de ablacion de direcciones de rechazo: se identifican las direcciones en el espacio de activaciones que correlacionan con respuestas de negativa y se eliminan o proyectan fuera del flujo residual mediante ediciones quirurgicas de los pesos. El pipeline Heretic automatiza este proceso de forma reproducible, buscando la ablacion minima necesaria para suprimir el comportamiento de rechazo sin degradar en exceso las capacidades generales. No se dispone de informacion sobre el numero de tokens adicionales de ajuste, la composicion exacta del dataset de calibracion ni si se aplico un ajuste fino posterior a la ablacion; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Mistral Small 2409.
- Generacion de codigo y matematicas a nivel de modelos de 22 B.
- Soporte nativo de tool calling y function calling (formato Mistral).
- Capacidad para razonamiento multi-paso y uso como agente en pipelines con herramientas externas.
- Multilingue: diez idiomas declarados (en, fr, de, es, it, pt, zh, ja, ru, ko).
- Comportamiento "decensored": ausencia (o reduccion drastica) de rechazos ante prompts que el modelo base rechazaria.
- No se declara soporte de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta a las capacidades generales, comparando directamente con el modelo base en tareas controladas.
- Red teaming y evaluacion de robustez: util para generar respuestas que los modelos alineados rechazan y analizar riesgos en pipelines de moderacion.
- Generacion creativa sin filtros: escritura de ficcion con tematicas sensibles donde el modelo base aplicaria rechazos, con contexto de 128.000 tokens para novelas o guiones largos.
- Procesamiento de documentos juridicos o medicos con lenguaje sensible: el modelo puede resumir o analizar contenido que dispararia negativas en variantes alineadas.
- Agentes autonomos con tool calling: al conservar el soporte nativo de function calling del modelo base, puede integrarse en pipelines de vLLM para tareas de automatizacion.
- Experimentacion en entornos de investigacion cerrados: despliegue en infraestructura propia (vLLM) para estudiar comportamiento multilingue en los diez idiomas declarados.
- Generacion de datos sinteticos para entrenamiento: util para producir datasets de instrucciones que cubran dominios censurados por modelos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas propias en la model card, y no se dispone de evaluaciones de la degradacion causada por la ablacion respecto al modelo base.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 44,5 GB solo para pesos, mas overhead de KV cache; se recomienda 80 GB (A100/H100) para contexto largo.
- Cuantizacion FP8: unos 22-23 GB de VRAM, cabe en una RTX 4090 (24 GB) con contexto moderado.
- Cuantizacion 4-bit (GPTQ/AWQ, si se generan a partir de los pesos): unos 12-13 GB, viable en RTX 3090, RTX 4090 y GPUs consumer de 16 GB o mas.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 con contexto completo; RTX 4090 para FP8 o cuantizacion 4-bit.
- Opciones de despliegue: vLLM (libreria declarada en el repo), llama.cpp/Ollama (requiere conversion a GGUF), TGI (compatibilidad no confirmada).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-Small-Instruct-2409-DiM-heretic | 22,2 B | 128.000 | MRL (acceso restringido) | Variante abliterated del base |
| mistralai/Mistral-Small-Instruct-2409 | 22,2 B | 128.000 | MRL | Modelo base alineado, con rechazos |
| Mistral-Small-Instruct-2501 | ~22 B | 32.768 | Apache 2.0 | Version posterior de Mistral Small, licencia permisiva |
| Otras variantes abliterated de Mistral Small | ~22 B | 128.000 | variable | Depende del autor; no disponible en detalle |

## Limitaciones y advertencias

- La ablacion de rechazos puede degradar sutilmente capacidades de razonamiento, seguir instrucciones o coherencia en temas sensibles; no hay benchmarks publicados que cuantifiquen esta perdida.
- Riesgo elevado de generar contenido danino, ilegal o inseguro: no debe desplegarse en aplicaciones de cara al publico sin capas externas de moderacion.
- Licencia MRL: restringe el uso comercial; es una licencia de investigacion, no Apache 2.0, y el acceso esta restringido (gated) en Hugging Face.
- Modelo de nicho con 38 descargas y ningun "like": no hay validacion comunitaria ni garantias de mantenimiento.
- Riesgo de alucinacion heredado del modelo base, potencialmente agravado en dominios donde el alineamiento actuaba como freno.
- Idiomas declarados limitados a diez; el rendimiento fuera de ellos no esta garantizado.
- El autor no documenta el dataset de calibracion de la ablacion ni los hiperparametros exactos, lo que dificulta la reproducibilidad completa.
- No se declara soporte de vision ni audio; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Referencia bibliografica declarada en tags: arxiv:2611.17846 (paper asociado al pipeline Heretic/ablacion, segun el autor)
- Repositorio vLLM: https://github.com/vllm-project/vllm
