# Tree-AI-lab/kouman-1.0-edge-1B

## Resumen

Kouman 1.0 Edge 1B es un modelo de lenguaje de 1.235.814.400 parametros desarrollado por Tree-AI-lab, un laboratorio centrado en inteligencia artificial para lenguas de Costa de Marfil. El modelo parte de meta-llama/Llama-3.2-1B y se ha adaptado para cubrir el baoule (bci), el dioula (dyu), el frances y el ingles, con un enfoque explicito en despliegue en dispositivos de borde (edge AI), moviles y entornos con recursos limitados. Es relevante porque aborda un hueco poco cubierto: la presencia de lenguas africanas de bajos recursos en modelos compactos que puedan ejecutarse localmente sin infraestructura de servidor.

La ficha tecnica disponible indica que el modelo se distribuye en multiplos formatos (safetensors, GGUF y ONNX), lo que facilita su integracion tanto en pipelines de Python como en llama.cpp, Ollama o runtimes moviles. El repositorio ocupa 41,0 GB, coherente con la publicacion conjunta de pesos en varios formatos y cuantizaciones. El acceso esta restringido en Hugging Face y requiere aceptar la licencia kouman-license-1.0 antes de descargar los pesos.

El modelo no publica en la informacion disponible una model card detallada con datos de entrenamiento, benchmarks ni especificaciones completas de contexto, por lo que esta ficha marca explicitamente como "no disponible" aquellos parametros que no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variantes con imatrix); safetensors en precision original; ONNX |
| Idiomas soportados | baoule (bci), dioula (dyu), frances (fr), ingles (en) |
| Licencia | kouman-license-1.0 (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

La informacion disponible indica que Kouman 1.0 Edge 1B es un ajuste del modelo meta-llama/Llama-3.2-1B, por lo que hereda la arquitectura transformer decoder-only de Llama 3.2, con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, si bien no se detallan en la informacion proporcionada los hiperparametros exactos ni la configuracion de capas del ajuste. El tag `imatrix` sugiere que las cuantizaciones GGUF se han generado con matrices de importancia (importance matrix) para preservar la calidad en precisiones reducidas, una practica habitual en llama.cpp.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de alineacion, ni innovaciones tecnicas especificas mas alla de la adaptacion multilingue a lenguas de Costa de Marfil. Tampoco se especifica si el ajuste fue por fine-tuning supervisado, continued pretraining o una combinacion.

## Capacidades

- Generacion de texto conversacional en baoule, dioula, frances e ingles.
- Comprension y generacion en lenguas de bajos recursos de Costa de Marfil, con foco en baoule y dioula.
- Traduccion y alternancia de codigo (code-switching) entre frances e ingles y las lenguas locales, segun los idiomas declarados.
- Ejecucion en dispositivos de borde: el etiquetado `edge-ai`, `mobile` y los formatos GGUF/ONNX apuntan a inferencia local en moviles y equipos de bajos recursos.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo solo de texto).

## Casos de uso

- Asistentes conversacionales en lenguas locales: el modelo puede desplegarse en aplicaciones moviles para atender consultas en baoule o dioula, cubriendo un nicho que los modelos generalistas no atienden y funcionando sin conexion gracias a su tamano de 1B.
- Traduccion frances-baoule y frances-dioula en entornos con conectividad limitada: al caber en dispositivos de borde, permite traduccion local en escuelas, centros de salud o administraciones rurales sin depender de la nube.
- Educacion y alfabetizacion digital: integracion en aplicaciones educativas que ofrezcan explicaciones y ejercicios en lenguas marfileñas, con el modelo ejecutandose en tablets o moviles de gama media.
- Atencion al ciudadano en servicios publicos: chatbots locales que respondan en frances y en lenguas nacionales, reduciendo la barrera linguistica en tramites administrativos.
- Preservacion linguistica: generacion de material textual y ejercicios en baoule y dioula para documentacion y ensenanza de estas lenguas.
- Prototipado rapido en investigacion: al estar disponible en GGUF y ONNX, sirve como base para experimentos de NLP en lenguas africanas de bajos recursos con hardware modesto.
- Despliegue en kioscos o terminales sin internet: el modelo puede empaquetarse con llama.cpp en dispositivos con poca VRAM para tareas de generacion de texto y respuesta a preguntas frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 2,5 GB de pesos mas overhead de activaciones, en torno a 3-4 GB; en cuantizacion Q4_K_M, alrededor de 0,8-1,0 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en servidor, A100 o H100 no son necesarias por el tamano del modelo, pero pueden usarse para servir muchas instancias en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas con cuantizacion agresiva.
- Cabe en CPU y moviles: si, especialmente en formato GGUF Q4 o en ONNX optimizado para edge.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints, runtime ONNX (ONNX Runtime, ejecucion en movil), y frameworks de Python que carguen safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tree-AI-lab/kouman-1.0-edge-1B | 1,24 B | no disponible | bci, dyu, fr, en | kouman-license-1.0 (gated) | Hugging Face, acceso restringido |
| meta-llama/Llama-3.2-1B | 1,24 B | 128 K (segun model card del base) | multilingue (foco en 8 idiomas) | Llama 3.2 Community License | Hugging Face, acceso abierto con aceptacion |
| Qwen2.5-1.5B | 1,54 B | 32 K (128 K en variantes) | multilingue amplio | Apache 2.0 | Hugging Face, abierto |
| Gemma 2 2B | 2,6 B | 8 K | multilingue | Gemma Terms of Use | Hugging Face, abierto con aceptacion |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados del modelo en la informacion disponible. Kouman se diferencia por su cobertura especifica de baoule y dioula y por su orientacion a edge, mientras que Llama 3.2 1B y Qwen2.5-1.5B ofrecen contextos mas amplios y licencias mas permisivas, pero sin cobertura declarada de estas lenguas.

## Limitaciones y advertencias

- Acceso restringido: los pesos requieren aceptar la licencia kouman-license-1.0 en Hugging Face; no es un modelo de descarga directa.
- Licencia no estandar: kouman-license-1.0 puede imponer restricciones adicionales al uso comercial; es necesario revisar sus terminos antes de integrarlo en produccion.
- Sesgos y calidad linguistica: al derivar de Llama 3.2 1B y ajustarse sobre lenguas de bajos recursos, es probable que la calidad en baoule y dioula sea desigual y que existan sesgos heredados del modelo base y del corpus de ajuste; no se documentan evaluaciones al respecto.
- Riesgo de alucinacion: inherente a modelos de 1B, especialmente en tareas de conocimiento factual y en lenguas con pocos datos.
- Contexto: no se especifica la longitud de contexto efectiva del ajuste; conviene asumir la del modelo base solo como referencia y validar en pruebas propias.
- Idiomas: fuera de bci, dyu, fr y en no hay garantia de comportamiento correcto.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con alternativas sin evaluaciones propias.
- Tamano del repositorio: 41,0 GB por la multiplicidad de formatos; la descarga completa no es necesaria si solo se usa un formato.

## Enlaces

- Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-1.0-edge-1B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia kouman-license-1.0: no disponible enlace publico en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
