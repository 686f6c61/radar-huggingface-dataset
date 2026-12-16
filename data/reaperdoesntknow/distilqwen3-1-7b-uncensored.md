# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un ajuste fino (SFT) del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, un modelo de 1.700 millones de parametros derivado de la familia Qwen3 y destilado a partir de un modelo mayor tipo MoE de 30B con 3B activos. Lo publica el usuario reaperdoesntknow bajo el paraguas de "Convergent Intelligence LLC: Research Division", dentro de una serie denominada DistilQwen3 orientada a despliegue en el borde (edge).

El modelo esta pensado para generacion de texto conversacional en entornos con recursos limitados: su tamano (2.031.739.904 parametros totales segun los metadatos del Hub, repositorio de 4,1 GB en safetensors) permite ejecutarlo en GPU de consumo. La variante "uncensored" implica un ajuste orientado a reducir rechazos, lo que tiene implicaciones importantes de seguridad y cumplimiento que se detallan en las limitaciones.

La relevancia actual es limitada pero real: la model card es una plantilla sin rellenar, no hay licencia declarada ni resultados de evaluacion, de modo que cualquier uso en produccion exige una evaluacion propia previa. Aun asi, la cadena de destilacion (30B-A3B a 1.7B) y el enfoque declarado de "Discrepancy Calculus" resultan interesantes como experimento de compresion de conocimiento en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); detalles concretos no disponibles |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | No aplica (el modelo base destilado no es MoE; el profesor 30B-A3B si lo era) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, apto para cuantizacion posterior a 8/4 bits con herramientas estandar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Descargas / likes | 1932 / 0 |
| Fecha de creacion | 2026-03-25 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante SFT (etiquetas: `trl`, `sft`) sobre reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, que a su vez es un modelo de 1.7B destilado por conocimiento a partir de un profesor de 30B de parametros totales con 3B activos (arquitectura MoE). La cadena de destilacion se presenta como parte de la serie DistilQwen3.

El autor menciona un marco matematico propio llamado "Discrepancy Calculus (DISC)", descrito como un enfoque de teoria de la medida en el que la distribucion de salida del profesor se descompone en componentes suaves (absolutamente continuos), de salto y de Cantor, con un operador de discrepancia que cuantifica el error estructural local. No se proporcionan hiperparametros de entrenamiento, volumen de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card es una plantilla sin rellenar y el texto sobre DISC esta truncado en la informacion disponible. Tampoco consta informacion sobre decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en un modelo de 1.7B parametros, orientado a despliegue en el borde.
- Razonamiento y codigo: capacidades heredadas de la familia Qwen3, aunque no hay evaluacion publicada que las cuantifique en esta variante.
- Modo "uncensored": el ajuste busca reducir negativas y rechazos del modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (Qwen3 lo soporta en sus versiones oficiales, pero no hay evidencia de que se haya preservado tras la destilacion y el SFT).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles (el modelo base Qwen3 es multilingue, pero no se documenta el soporte tras el ajuste).
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles. La etiqueta `arxiv:1910.09700` corresponde a la calculadora de impacto ambiental de Lacoste et al., no a una capacidad del modelo.

## Casos de uso

- Prototipado conversacional en local: el modelo cabe en GPU de consumo y permite iterar sobre chatbots de proposito general sin coste de API, util para pruebas de concepto y desarrollo de interfaces.
- Generacion de texto en dispositivos de borde: con 1.7B de parametros y pesos en safetensors de 4,1 GB, es candidato para portatiles, mini-PC o equipos con GPU integrada tras cuantizacion a 4 bits.
- Filtrado y clasificacion de contenido en pipelines internos: al ser un modelo "uncensored", puede emplearse como generador de datos sinteticos o como clasificador de casos limite donde los modelos alineados rechazan la peticion, siempre con revision humana.
- Experimentacion academica en destilacion: sirve como caso de estudio de una cadena de destilacion 30B-A3B a 1.7B con SFT posterior, interesante para investigar perdida de capacidades y efectos del ajuste sin censura.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion o guiones donde el autor necesita menos negativas del modelo, con la advertencia de que la salida debe revisarse.
- Base para ajustes especificos de dominio: al ser un modelo pequeno y con licencia no declarada, puede partirse de el para SFT en tareas concretas (soporte, resumen) una vez aclarada la licencia con el autor.
- Evaluacion comparativa de modelos destilados: util como referencia en estudios que midan el impacto del ajuste "uncensored" frente al modelo base destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y no hay comparaciones con modelos similares publicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 4,1 GB de pesos mas overhead de activaciones y KV cache (del orden de 5-6 GB en total). En cuantizacion 8 bits, alrededor de 2,2-2,5 GB; en 4 bits, alrededor de 1,2-1,5 GB. Estas cifras son estimaciones a partir del tamano del repositorio, no datos publicados.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4 bits cabe en GPUs de 4 GB e incluso en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con al menos 4-6 GB de VRAM segun cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp, Ollama o vLLM tras conversion a GGUF o formatos compatibles, aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1.7B en una RTX 4090 se esperaria un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2,03B | No disponible | No disponible | Hugging Face (1932 descargas) | SFT sobre destilado de 30B-A3B; sin evaluacion |
| Qwen3-1.7B (oficial) | 1,7B | No disponible en la informacion | Apache 2.0 (segun la familia Qwen3) | Hugging Face | Modelo oficial con model card completa y benchmarks |
| Qwen3-0.6B (oficial) | 0,6B | No disponible en la informacion | Apache 2.0 (segun la familia Qwen3) | Hugging Face | Alternativa mas ligera de la misma familia |
| Modelos destilados de 1.7B de la comunidad | ~1,7-2B | Variable | Variable | Hugging Face | Calidad y soporte muy heterogeneos |

La comparativa se basa en el conocimiento general de la familia Qwen3; no hay datos de benchmarks de esta variante que permitan una comparacion cuantitativa. Frente al Qwen3-1.7B oficial, esta variante no ofrece documentacion, licencia ni evaluacion, por lo que en produccion el modelo oficial es la opcion mas segura salvo que se necesite explicitamente el comportamiento sin censura.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto. Cualquier afirmacion sobre capacidades es una inferencia a partir del modelo base.
- Licencia no disponible: no se puede asumir uso comercial. Es imprescindible contactar con el autor antes de desplegarlo en produccion.
- Ajuste "uncensored": reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: los modelos de 1.7B tienen una tasa de alucinacion alta en tareas de conocimiento factual; la destilacion desde un profesor de 30B no elimina este problema.
- Perdida de capacidades por destilacion: no hay evaluacion que confirme que el modelo conserva razonamiento, codigo o multilingueismo del Qwen3 original.
- Contexto e idiomas desconocidos: no se documenta la ventana de contexto efectiva ni el soporte multilingue tras el ajuste.
- Trazabilidad limitada: el autor publica bajo un nombre de usuario personal y una entidad ("Convergent Intelligence LLC") sin verificacion externa; el marco DISC no esta publicado ni revisado por pares en la informacion disponible.
- Sin soporte comunitario: 0 likes y sin issues ni discusion documentada; el mantenimiento futuro es incierto.
- Uso en produccion: solo recomendable tras evaluacion propia de calidad, seguridad y cumplimiento normativo, y con la licencia aclarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor (serie DistilQwen3): https://huggingface.co/reaperdoesntknow
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
