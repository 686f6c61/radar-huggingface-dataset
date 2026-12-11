# ngocthinh0907/blogenius-qwen-vi-keyword-gguf

## Resumen

blogenius-qwen-vi-keyword-gguf es un ajuste fino por adaptadores LoRA (SFT) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario ngocthinh0907 en formato GGUF para inferencia con llama.cpp y derivados. Por el nombre del repositorio y las etiquetas, el ajuste parece orientado a la generacion de palabras clave en vietnamita (vi-keyword) en el contexto de un sistema llamado blogenius, aunque la model card no lo documenta de forma explicita. El modelo base es un transformer decoder-only denso de 1.543.714.304 parametros (~1,5 B), desarrollado por Alibaba Qwen.

El interes practico del artefacto reside en su tamano reducido y su empaquetado GGUF, que permiten ejecutarlo en CPU o en GPUs de consumo con muy poca VRAM, algo relevante para tareas de generacion de texto acotadas y de bajo coste. No obstante, la informacion publicada es muy escasa: la model card es la plantilla por defecto de Hugging Face sin cumplimentar, no se declaran idiomas, licencia, datos de entrenamiento ni hiperparametros, y no hay resultados de evaluacion.

Se trata, por tanto, de un ajuste comunitario pequeno y poco documentado, util como referencia para quien quiera reproducir un flujo PEFT + GGUF sobre Qwen2.5-1.5B-Instruct, pero sin garantias de calidad ni soporte declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Qwen2.5-1.5B-Instruct); ajuste mediante LoRA/SFT (PEFT) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, aunque el valor efectivo tras el ajuste no se declara) |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF; los niveles concretos de cuantizacion no se detallan) |
| Idiomas soportados | no disponible (por el nombre del repositorio, orientado a vietnamita; el modelo base es multilingue) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 2,0 GB); adaptadores LoRA entrenados con PEFT 0.22.0 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU, embeddings atados y RoPE para la codificacion posicional. Sobre el se aplico un ajuste supervisado (SFT) mediante LoRA, segun las etiquetas del repositorio (lora, sft, peft, trl). El resultado se convirtio a GGUF para su distribucion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens, la longitud de las secuencias, la tasa de aprendizaje, el rango de LoRA ni si hubo etapas de RLHF o DPO. La model card no incluye hiperparametros ni detalles del procedimiento. Tampoco se documentan innovaciones tecnicas propias mas alla del uso de PEFT y de la conversion a GGUF.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de palabras clave, presumiblemente en vietnamita, segun el nombre del repositorio (no confirmado en la model card).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,5 B parametros.
- Capacidad multilingue heredada del modelo base (el ajuste podria haber reducido el rendimiento en idiomas distintos del vietnamita, sin datos para confirmarlo).
- Soporte de tool calling y function calling: no confirmado para este ajuste concreto; el modelo base lo soporta de forma parcial.
- Modo thinking, vision o audio: no disponible.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Extraccion de palabras clave en vietnamita: el modelo puede recibir un texto y devolver una lista de terminos clave, que es el uso que sugiere su nombre; adecuado por su bajo coste de inferencia y su tamano reducido.
- Etiquetado de contenidos para CMS o blogs: integrado en un pipeline de publicacion para generar tags automaticos a partir del cuerpo del articulo, con latencia baja en CPU.
- Prototipado rapido de tareas NLP en local: sirve para validar flujos de generacion con llama.cpp u Ollama antes de invertir en modelos mayores.
- Clasificacion y resumen de textos cortos: con prompts acotados, puede generar resumenes breves o categorias, aunque con fiabilidad limitada por el tamano.
- Filtrado previo en pipelines de datos: uso como primer paso barato para descartar o etiquetar documentos antes de pasarlos a un modelo mayor.
- Educacion y experimentacion: util como ejemplo reproducible de ajuste LoRA + exportacion GGUF sobre Qwen2.5 para cursos o talleres.
- Asistente conversacional ligero en dispositivos con recursos limitados: puede desplegarse en entornos sin GPU dedicada para tareas de chat simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en cuantizacion Q4_K_M (pesos de ~1 GB) y aproximadamente 3 GB en FP16 (pesos de ~3 GB), mas el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput alto en CPU moderna y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| blogenius-qwen-vi-keyword-gguf | ~1,5 B | no disponible | no disponible | GGUF | Ajuste LoRA comunitario, documentacion minima |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo base oficial, multilingue y bien documentado |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa mas ligera para tareas simples |
| Llama 3.2 1B Instruct | ~1,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta con contexto amplio y licencia con restricciones |

## Limitaciones y advertencias

- La model card esta sin cumplimentar: no se declaran licencia, idiomas, datos de entrenamiento ni limitaciones, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion elevado por el tamano del modelo (1,5 B) y por la falta de evaluacion.
- Posible sesgo hacia el dominio y el idioma de los datos de ajuste (probablemente vietnamita y contenidos de blog), con degradacion en otros idiomas o dominios.
- Sin garantias de calidad ni de soporte por parte del autor; el repositorio tiene 0 likes y un volumen de descargas bajo.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (Apache 2.0 en Qwen2.5) y contactar con el autor antes de un despliegue comercial.
- El contexto efectivo tras el ajuste no esta documentado; no se debe asumir la ventana completa de 32.768 tokens del modelo base.
- La cuantizacion GGUF concreta no se especifica, lo que dificulta estimar la perdida de calidad respecto a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ngocthinh0907/blogenius-qwen-vi-keyword-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia sobre impacto computacional citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
