# nkpz/Qwen4-35B-A3B-NotVeryNice-GGUF

## Resumen

Qwen4-35B-A3B-NotVeryNice-GGUF es una cuantizacion GGUF publicada por el usuario nkpz sobre el modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva de la familia Qwen 4 en su variante 35B-A3B (arquitectura Mixture of Experts con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token). El autor indica que el modelo se ha producido mediante un metodo de destilacion de prompts sin entrenamiento que genera LORAs, implementado en una rama personalizada de llama.cpp, y lo describe como "Qwen 4 35B A3B, but not very nice", lo que sugiere un ajuste orientado a eliminar restricciones de alineacion y filtros de contenido.

El modelo se distribuye exclusivamente en formato GGUF (36,6 GB de repositorio) y esta pensado para inferencia local con llama.cpp y runtimes compatibles. La informacion publica disponible es muy limitada: no hay model card detallada, no se declaran licencia, idiomas ni pipeline, y el repositorio no registra descargas ni likes en el momento de la consulta. Los datos de parametros totales confirmados por safetensors ascienden a 56.376.690.560, una cifra superior a los 35B que sugiere el nombre, lo que conviene tener en cuenta al planificar el despliegue.

Por su naturaleza (variante "uncensored" derivada de un modelo base Qwen 4 y producida con un metodo experimental de destilacion de prompts), debe tratarse como un artefacto de investigacion y no como un modelo listo para produccion sin una evaluacion previa de calidad, seguridad y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la convencion de nombres A3B de la familia Qwen; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token segun el sufijo A3B del nombre; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene cuantizaciones GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con imatrix segun los tags) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen 4 en su variante MoE 35B-A3B, es decir, un transformer con mezcla de expertos en el que solo una fraccion reducida de parametros (del orden de 3 mil millones) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

El elemento diferencial de esta publicacion es el proceso de ajuste: el autor afirma haber utilizado un metodo de destilacion de prompts sin entrenamiento (training-free prompt distillation) que produce LORAs, ejecutado sobre una rama personalizada de llama.cpp publicada en su repositorio de GitHub. No se detalla la composicion del dataset de prompts, el rango de los adaptadores ni los hiperparametros empleados. La cuantizacion se ha realizado en formato GGUF con imatrix, lo que sugiere el uso de una matriz de importancia para preservar la calidad en niveles de compresion agresivos.

## Capacidades

- Generacion de texto conversacional en modo chat, segun el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen 4, aunque sin evaluacion publica que lo confirme en esta variante.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; se desconoce si conserva el soporte multilingue del modelo base.
- Modo thinking con etiquetas think: no confirmado.
- Vision o audio: no disponible.
- Ajuste orientado a reducir restricciones de alineacion ("uncensored"), segun la descripcion del autor y el modelo base del que deriva.

## Casos de uso

- Experimentacion con metodos de destilacion de prompts: el modelo sirve como ejemplo practico de LORAs generados sin entrenamiento mediante la rama de llama.cpp del autor, util para investigadores que quieran reproducir o evaluar la tecnica.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp en equipos con suficiente memoria, lo que facilita pruebas offline sin dependencia de APIs.
- Investigacion sobre alineacion y filtros de contenido: al ser una variante "uncensored", permite estudiar el comportamiento de modelos sin salvaguardas en entornos controlados de laboratorio.
- Evaluacion comparativa de cuantizaciones: el uso de imatrix y distintos niveles GGUF permite analizar la degradacion de calidad segun la compresion en un MoE de esta escala.
- Generacion de texto creativo sin restricciones tematicas: para proyectos de escritura que requieran respuestas no filtradas, siempre con revision humana posterior.
- Prototipado de asistentes conversacionales en local: para validar flujos de chat multi-turno antes de migrar a un modelo con licencia clara y soporte comercial.
- Base para fine-tuning posterior: al ser un modelo derivado y de pesos abiertos en GGUF, puede servir de punto de partida para adaptaciones con LoRA en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56,4 mil millones de parametros totales, en cuantizacion Q4 el peso ronda los 30-33 GB, por lo que se necesitan al menos 32 GB de VRAM o memoria unificada; en Q8 se superan los 55 GB y en FP16 los 110 GB.
- GPU recomendadas: A100 80 GB o H100 para precisiones altas; en consumer, RTX 4090 (24 GB) no es suficiente para el modelo completo y requeriria offloading a RAM del sistema.
- Cabe en consumer GPU: solo en configuraciones con memoria unificada grande (por ejemplo, Apple Silicon con 64 GB o mas) o mediante offloading parcial en llama.cpp con 24 GB de VRAM y RAM abundante.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no soportan GGUF de forma directa en todas sus versiones.
- Latencia y throughput: no disponibles; al ser un MoE con unos 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| nkpz/Qwen4-35B-A3B-NotVeryNice-GGUF | 56,4B totales (aprox. 3B activos) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (modelo base) | 35B-A3B segun nombre | no disponible | no disponible | GGUF | Hugging Face |
| Familia Qwen 4 oficial (variante 35B-A3B) | 35B-A3B | no disponible | no disponible | safetensors y GGUF | Hugging Face |

La comparativa se limita a los artefactos citados en la informacion disponible; no se dispone de datos de rendimiento ni de licencia que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, evaluacion ni limitaciones conocidas.
- Licencia no declarada: no puede asumirse uso comercial permitido; es imprescindible verificar la licencia del modelo base Qwen 4 y del derivado AtomicChat antes de cualquier despliegue.
- Variante "uncensored": la eliminacion de filtros de alineacion incrementa el riesgo de generar contenido danino, sesgado o legalmente problematico; requiere moderacion externa en produccion.
- Riesgo de alucinacion: sin benchmarks publicados no hay evidencia de la calidad real tras la destilacion de prompts y la cuantizacion.
- Discrepancia entre nombre y parametros: el nombre indica 35B-A3B pero safetensors reporta 56,4B totales, lo que puede afectar a las estimaciones de memoria y a la comparabilidad.
- Idiomas no declarados: se desconoce si conserva el soporte multilingue del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes, sin validacion por parte de la comunidad.
- Metodo experimental: la destilacion de prompts sin entrenamiento es una tecnica de investigacion sin garantias de estabilidad ni de preservacion de capacidades.
- Sin soporte de vLLM/TGI confirmado: el despliegue en produccion a gran escala queda limitado a runtimes compatibles con GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkpz/Qwen4-35B-A3B-NotVeryNice-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Rama de llama.cpp del autor: https://github.com/nkpz/llama.cpp/tree/prompt-distill
