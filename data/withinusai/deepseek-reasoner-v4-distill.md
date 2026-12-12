# WithinUsAI/DeepSeek.Reasoner-V4-Distill

## Resumen

WithinUsAI/DeepSeek.Reasoner-V4-Distill es un ajuste fino (finetune) publicado por el usuario WithinUsAI sobre el modelo base 11-47/DeepSeek.Reasoner. No se trata de un modelo oficial de DeepSeek, sino de una destilacion de razonamiento de la comunidad construida sobre una base de aproximadamente 111 millones de parametros, segun los pesos en safetensors del repositorio. El modelo se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

La relevancia de esta ficha es limitada y conviene ser transparente: el repositorio no incluye model card publica con detalles de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. La informacion disponible se reduce a metadatos de Hugging Face: etiquetas, datasets de ajuste fino referenciados, tamano del repositorio (4,2 GB) y el modelo base. Cualquier dato tecnico adicional debe considerarse no disponible y no se ha inferido ni inventado.

Por tanto, esta ficha documenta lo que se puede verificar y marca explicitamente como no disponible todo lo demas. Se recomienda precaucion antes de usarlo en produccion: el modelo es un finetune comunitario de terceros, con cero descargas y cero likes en el momento de la consulta, sin evaluacion publica conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta custom_code; no se detalla en la informacion) |
| Parametros totales | 111.139.717 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base 11-47/DeepSeek.Reasoner ni sobre la estructura del finetune. La etiqueta `custom_code` indica que el repositorio requiere codigo personalizado para cargar el modelo, lo que sugiere una implementacion no estandar, pero no se detalla cual. El tamano de 111 millones de parametros y un repositorio de 4,2 GB apuntan a un modelo pequeno con pesos posiblemente en precision alta (fp32) o con artefactos adicionales, aunque esto no se confirma en la informacion.

Respecto al entrenamiento, los metadatos indican que el ajuste fino se realizo sobre dos datasets: beyoru/Deepseek-v4-pro-max-distill-1500x y Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500. No se especifica el numero de tokens, la composicion exacta, ni si hubo RLHF, DPO o destilacion supervisada mas alla de lo que sugieren los nombres de los datasets. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de idioma del repositorio.
- Razonamiento y destilacion de trazas de razonamiento, a juzgar por el nombre del modelo y los datasets de ajuste fino orientados a razonamiento y codigo.
- Generacion de codigo, dado el dataset Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500 referenciado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion e investigacion sobre destilacion de razonamiento: el modelo puede servir como banco de pruebas para estudiar como se comporta un finetune de 111 M de parametros entrenado sobre trazas de razonamiento, en un entorno controlado y con acceso restringido.
- Prototipado de generacion de codigo en ingles: por su vinculacion con un dataset de razonamiento y codigo, puede emplearse para generar fragmentos de codigo en fases tempranas de desarrollo, siempre con revision humana.
- Educacion y demostraciones: util para ilustrar en clase o en articulos como un modelo pequeno destilado puede abordar tareas de razonamiento basico, dado su reducido tamano.
- Pruebas de integracion de codigo personalizado: la etiqueta custom_code permite evaluar pipelines de carga no estandar en frameworks internos antes de adoptar modelos mayores.
- Generacion de texto asistida en ingles para tareas acotadas (resumenes cortos, respuestas a preguntas simples) en entornos donde el coste computacional es critico.
- Evaluacion comparativa de finetunes comunitarios: sirve como referencia en estudios sobre calidad de destilaciones de la comunidad frente a modelos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111 M de parametros, en fp16 rondaria los 0,25 GB de pesos; en fp32, unos 0,45 GB. A esto hay que sumar memoria para el contexto y el runtime, por lo que en la practica cabria en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabria en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: al requerir custom_code, la carga puede necesitar `trust_remote_code=True` en transformers; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo comunitario de terceros (WithinUsAI), no oficial de DeepSeek; el nombre puede inducir a confusion sobre su procedencia.
- Sin model card detallada, sin benchmarks y con cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su reproducibilidad.
- Requiere codigo personalizado (custom_code), lo que implica riesgos de seguridad al ejecutar codigo de terceros con `trust_remote_code`.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no evaluado; al ser un modelo pequeno destilado, la fiabilidad en tareas complejas es incierta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre los datos de entrenamiento impide verificar la procedencia y las obligaciones asociadas a los datasets referenciados.
- No recomendado para produccion sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/DeepSeek.Reasoner-V4-Distill
- Modelo base: https://huggingface.co/11-47/DeepSeek.Reasoner
- Dataset de ajuste fino: https://huggingface.co/datasets/beyoru/Deepseek-v4-pro-max-distill-1500x
- Dataset de ajuste fino: https://huggingface.co/datasets/Banaxi-Tech/Deepseek-V4-Reasoning-Code-2500
