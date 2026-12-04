# pranil00/llama-3-8b-bnb-4bit-BYM

## Resumen

`pranil00/llama-3-8b-bnb-4bit-BYM` es una variante del modelo Llama 3 de 8.000 millones de parametros de Meta, modificada mediante una tecnica de *abliteracion* (eliminacion de rechazos o *refusal removal*) denominada Arbitrary-Rank Ablation (ARA). El autor, pranil00, la ha generado de forma autonoma con su herramienta Break Your Model (BYM), un pipeline que automatiza la extraccion y ablacion de direcciones de rechazo en los pesos del modelo base. El resultado es un modelo que, teoricamente, responde a peticiones que el modelo original rechazaria por politicas de seguridad.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion en seguridad de IA, no de un modelo de proposito general para produccion. El repositorio ocupa solo 0,2 GB, lo que sugiere que contiene pesos cuantizados a 4 bits (bitsandbytes) y posiblemente no el modelo completo. No hay informacion publica sobre el proceso de evaluacion, los datos de entrenamiento adicionales ni los resultados de benchmarks, y el modelo no registra descargas ni interacciones en Hugging Face.

La model card es extremadamente escueta y no documenta el pipeline de ablacion, los hiperparametros usados ni las metricas de exito de la eliminacion de rechazos. Cualquier uso en produccion deberia considerarse experimental y sujeto a una evaluacion de seguridad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B, modificado por ablacion) |
| Parametros totales | 8.000 millones (aproximado, heredado de Llama 3 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se asume 8.192 tokens por herencia de Llama 3 8B, sin confirmar) |
| Tipos de cuantizacion | 4 bits (bitsandbytes, segun el nombre del repositorio) |
| Idiomas soportados | no disponible (se asume herencia multilingue de Llama 3, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y RoPE para codificacion posicional. Sobre esos pesos, el pipeline BYM aplica Arbitrary-Rank Ablation (ARA), una tecnica que identifica direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y las proyecta fuera de la matriz de pesos, de forma analoga a la abliteracion clasica pero permitiendo un rango arbitrario de direcciones a eliminar.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores a la ablacion. La model card indica que el proceso se ejecuto en Apple Silicon con backend Metal (`mps`), lo que implica que la ablacion se realizo en hardware de consumo, no en GPUs de datacenter. No se documentan hiperparametros, capas objetivo ni metricas de exito de la ablacion.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3 8B.
- Razonamiento y respuesta a instrucciones, presumiblemente con menor tasa de rechazos que el modelo original.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling: no confirmado en esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no documentadas; se asume herencia de Llama 3, pero sin verificacion.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigacion en seguridad de IA: el modelo sirve como objeto de estudio para analizar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo y que riesgos introduce.
- Evaluacion de robustez de filtros: permite comprobar si los clasificadores de contenido de un pipeline de moderacion detectan respuestas que el modelo base habria rechazado.
- Red teaming controlado: usar el modelo como generador de respuestas adversarias en entornos aislados para entrenar defensas.
- Estudio de alineacion: comparar la distribucion de respuestas del modelo ablacionado frente al original para cuantificar el efecto de ARA.
- Reproducibilidad de tecnicas de ablacion: validar el pipeline BYM en hardware Apple Silicon y documentar diferencias con abliteracion clasica.
- Docencia en seguridad de modelos: ilustrar en un curso o taller como una modificacion de pesos puede alterar las politicas de rechazo sin reentrenamiento.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones orientadas al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 4 bits, el peso de los parametros ronda los 4-5 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en 4 bits (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: al ser pesos bitsandbytes, requiere transformers con `load_in_4bit`; no es directamente compatible con llama.cpp u Ollama sin conversion previa a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranil00/llama-3-8b-bnb-4bit-BYM | 8B | no disponible | Abliteracion ARA | Apache 2.0 | Hugging Face |
| meta-llama/Meta-Llama-3-8B | 8B | 8.192 tokens | Ninguna (alineado) | Llama 3 Community License | Hugging Face |
| mlabonne/llama-3-8b-Instruct-abliterated | 8B | 8.192 tokens | Abliteracion clasica | Llama 3 Community License | Hugging Face |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 131.072 tokens | Sin ablacion, fine-tuning | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion en seguridad: la ablacion elimina rechazos, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro.
- No apto para produccion: sin benchmarks, sin evaluacion de calidad y sin documentacion del pipeline, no hay garantias de comportamiento estable.
- Riesgo elevado de alucinacion: la ablacion puede degradar la coherencia del modelo base, y no se han publicado evaluaciones al respecto.
- Sesgos heredados: los sesgos del Llama 3 original persisten y pueden amplificarse por la perdida de rechazos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el uso.
- Idiomas y contexto no documentados: no se puede confirmar el soporte multilingue ni la ventana real de contexto.
- Repositorio de 0,2 GB: puede contener pesos incompletos o parciales; verificar antes de cargar.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el modelo funcione correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/llama-3-8b-bnb-4bit-BYM
- Repositorio de la herramienta BYM: https://github.com/PranilShah-08/break-your-model
- Modelo base Llama 3 8B: https://huggingface.co/meta-llama/Meta-Llama-3-8B
