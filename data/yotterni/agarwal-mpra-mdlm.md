# yotterni/agarwal-mpra-mdlm

## Resumen

MDLM on Agarwal MPRA es un modelo generativo de secuencias de ADN desarrollado por el usuario yotterni, asociado al proyecto de investigacion dna-inpaint del grupo synbioml. Se trata de los pesos del generador MDLM (Masked Diffusion Language Model) entrenados sobre el benchmark Agarwal Joint, en el marco del trabajo *Controllable nucleic acid sequence design via inpainting and activity profile conditioning*. El modelo resuelve el problema del diseno controlable de secuencias de acidos nucleicos: generar o completar (inpainting) secuencias de ADN condicionadas a perfiles de actividad medidos experimentalmente en ensayos MPRA (Massively Parallel Reporter Assay).

El checkpoint corresponde al paso 40.000 del entrenamiento y contiene 40.226.925 parametros en 153 tensores FP32. No es un modelo de lenguaje: es un modelo biologico de secuencias que opera sobre alfabeto de ADN y predicciones de actividad en multiples lineas celulares (HepG2, WTC11 y K562). Su relevancia es la de un artefacto de investigacion reproducible para quien quiera replicar o extender el trabajo de diseno generativo de secuencias reguladoras.

La publicacion es reciente (diciembre de 2026) y no cuenta con descargas ni interacciones, lo que sugiere un modelo de acompanamiento de un paper mas que un modelo de produccion. Requiere el framework propietario GenerativeLegNet del proyecto; no existe adaptador para Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDLM (Masked Diffusion Language Model) sobre framework GenerativeLegNet |
| Parametros totales | 40.226.925 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 153 tensores FP32) |

## Arquitectura y entrenamiento

El modelo es un generador MDLM, es decir, un modelo de difusion sobre espacio discreto que aplica enmascaramiento (masking) iterativo para generar secuencias. Se apoya en el framework GenerativeLegNet del proyecto dna-inpaint, que combina capas convolucionales y atencion para modelar secuencias genomicas. Los pesos incluyen buffers persistentes y estadisticas de normalizacion en el orden original del entrenamiento.

El entrenamiento se realizo sobre el benchmark Agarwal Joint, que agrega datos MPRA de tres lineas celulares. El checkpoint publicado corresponde al paso 40.000. El modelo fue evaluado tanto en generacion de novo como en tarea de inpainting (rellenar regiones enmascaradas de una secuencia). Una innovacion destacable es el condicionamiento por perfil de actividad: el generador puede guiarse por las predicciones de actividad en cada linea celular para producir secuencias con propiedades deseadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Generacion de novo de secuencias de ADN con condicionamiento por perfil de actividad en tres lineas celulares (HepG2, WTC11, K562).
- Inpainting de secuencias: relleno de regiones enmascaradas respetando el contexto y el perfil de actividad objetivo.
- Modelado de actividad MPRA: el generador se acopla a un predictor de actividad para guiar la generacion.
- Manejo de etiquetas de canal con orden biologico documentado (HepG2, WTC11, K562), con mapeo desde claves legacy en config.json.
- Carga directa de tensores mediante safetensors y PyTorch, sin dependencia de Transformers.
- No soporta tool calling, function calling, agentes ni capacidades multilingues de lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Diseno de bibliotecas de secuencias reguladoras: generar candidatos de ADN con actividad predicha alta en una linea celular concreta para su posterior validacion experimental en ensayos MPRA.
- Inpainting de elementos cis-reguladores: completar regiones desconocidas de un promotor o enhancer manteniendo el contexto funcional y el perfil de actividad observado.
- Estudio de especificidad celular: generar secuencias con actividad diferencial entre HepG2, WTC11 y K562 para investigar determinantes de especificidad de tejido.
- Benchmarking de modelos generativos biologicos: usar el checkpoint como referencia reproducible en comparaciones de generacion de secuencias condicionadas.
- Aumento de datos para entrenamiento de predictores: producir secuencias sinteticas con perfiles de actividad conocidos para ampliar datasets de entrenamiento de modelos de regulacion genica.
- Reproduccion de resultados de investigacion: cargar los pesos y verificar salidas del backbone en lotes sinteticos para auditar la fidelidad de la conversion, tal como documenta la model card.
- Exploracion de diseno condicionado en laboratorio seco: priorizar candidatos antes de sintesis, reduciendo el coste de validacion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo fue evaluado en generacion de novo e inpainting dentro del trabajo de referencia, pero no incluye cifras numericas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 160 MB para los pesos (40,2 M de parametros x 4 bytes), mas memoria para activaciones y buffers; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (RTX 3060, RTX 4090, A100, H100); el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: carga directa con safetensors y PyTorch; requiere el codigo del framework GenerativeLegNet (no incluido en el repo). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la implementacion del framework y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDLM on Agarwal MPRA (este) | 40,2 M | no disponible | Generacion/inpainting de ADN condicionada | no disponible | Hugging Face, requiere framework propio |
| Otros generadores de secuencias del proyecto dna-inpaint | no disponible | no disponible | Generacion de ADN | no disponible | Repo del proyecto |
| Modelos genomicos tipo LegNet | no disponible | no disponible | Prediccion de actividad MPRA | no disponible | Publicaciones asociadas |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El benchmark evalua predicciones del modelo; no establece actividad experimental ni especificidad biologica real. Cualquier validacion requiere ensayos de laboratorio.
- El repositorio no incluye el codigo del framework GenerativeLegNet necesario para ejecutar el modelo; la revision publica del proyecto (9cc3c8f) tiene un layout de modulos distinto al de la implementacion probada.
- El orden de canales almacenado no coincide con el orden biologico: es imprescindible aplicar el mapeo de config.json una sola vez en la frontera del modelo; hacerlo mal produce interpretaciones erroneas de las predicciones.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Sin adaptador de Transformers, lo que limita la integracion en pipelines estandar de Hugging Face.
- Riesgo de sobreajuste al benchmark Agarwal y de generalizacion limitada a otras lineas celulares o ensayos MPRA distintos.
- Sesgos biologicos: el modelo refleja la distribucion del dataset de entrenamiento y puede sobrerrepresentar motivos o patrones frecuentes en esas tres lineas celulares.
- No apto para uso clinico ni diagnostico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yotterni/agarwal-mpra-mdlm
- Repositorio del proyecto: https://github.com/synbioml/dna-inpaint
