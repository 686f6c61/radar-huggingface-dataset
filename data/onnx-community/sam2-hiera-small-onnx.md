# onnx-community/sam2-hiera-small-ONNX

## Resumen

SAM 2 (Segment Anything Model 2) es el modelo de segmentacion de imagenes y video desarrollado por Meta AI, sucesor del SAM original. La variante `sam2-hiera-small` emplea un backbone Hiera (transformer jerarquico) de tamano pequeno y esta disenada para segmentacion promptable: dado un punto, caja o mascara de entrada, produce mascaras de alta calidad en imagenes y propagacion temporal en video. Este repositorio concreto, `onnx-community/sam2-hiera-small-ONNX`, es una conversion a formato ONNX mantenida por la comunidad onnx-community, pensada para despliegue en entornos de inferencia ligeros (ONNX Runtime, navegador via Transformers.js, edge).

La relevancia de esta ficha radica en que ofrece el modelo en un formato portable y estandar que permite ejecutar segmentacion promptable fuera de los frameworks nativos de PyTorch. El repo ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. El modelo base es `facebook/sam2-hiera-small`.

Es importante subrayar que se trata de una conversion de pesos, no de un modelo entrenado de nuevo: las capacidades, sesgos y limitaciones son las del SAM 2 original de Meta, y esta ficha debe leerse en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con backbone Hiera (transformer jerarquico) y cabecera de segmentacion promptable |
| Parametros totales | no disponible (variante "small" de la familia SAM 2; el dato exacto no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no opera con ventana de contexto textual) |
| Tipos de cuantizacion | no disponible de forma explicita; el repo contiene pesos ONNX, potencialmente en varias precisiones, pero no se detalla en la informacion |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SAM 2 combina un codificador de imagen basado en Hiera con un modulo de memoria que permite propagar mascaras a lo largo de fotogramas de video. La variante `hiera-small` reduce la profundidad y anchura del backbone respecto a las versiones base y large, priorizando velocidad y huella de memoria sobre precision maxima. El modelo es promptable: acepta puntos, cajas delimitadoras o mascaras previas como indicaciones y devuelve mascaras segmentadas, con soporte de refinamiento iterativo.

En cuanto al entrenamiento, esta ficha no dispone de los detalles del dataset ni del numero de tokens o imagenes empleados en el entrenamiento original de SAM 2; esa informacion no figura en los datos proporcionados. La conversion ONNX no altera los pesos ni reentrena el modelo: solo transforma el grafo y los tensores a un formato portable. No se documentan en la informacion disponible innovaciones adicionales especificas de esta conversion (por ejemplo, optimizaciones de grafo, fusion de operadores o decodificacion especulativa).

## Capacidades

- Segmentacion de imagenes promptable mediante puntos, cajas o mascaras de entrada.
- Segmentacion y seguimiento de objetos en video con propagacion temporal a traves del modulo de memoria.
- Generacion de multiples mascaras candidatas por prompt y seleccion de la mejor.
- Refinamiento iterativo de mascaras con indicaciones adicionales.
- Ejecucion en ONNX Runtime, lo que habilita despliegue en CPU, GPU y entornos web/edge.
- Compatibilidad con pipelines de Transformers.js para uso en navegador (segun la practica habitual de onnx-community; no confirmado en la model card proporcionada).
- No soporta generacion de texto, tool calling, agentes ni capacidades linguisticas: es un modelo puramente de vision.

## Casos de uso

- Edicion de imagen asistida: el usuario hace clic sobre un objeto y el modelo devuelve una mascara precisa que se usa para recortar, rellenar o aplicar efectos en herramientas de diseno.
- Rotoscopia y postproduccion de video: propagacion de mascaras fotograma a fotograma para aislar sujetos y aplicar correccion de color o composicion sin trabajo manual cuadro a cuadro.
- Anotacion de datasets de vision: generacion semiautomatica de mascaras de segmentacion para acelerar el etiquetado en proyectos de entrenamiento de otros modelos.
- Analisis medico o cientifico de imagenes: segmentacion de regiones de interes (celulas, tejidos, estructuras) con prompts de punto o caja, siempre con supervision experta.
- Vision por computador en el navegador: al estar en ONNX, permite segmentacion interactiva en aplicaciones web sin enviar imagenes a un servidor, util para privacidad.
- Automatizacion de flujos de vision en edge: despliegue en dispositivos con recursos limitados para tareas de conteo, seguimiento o deteccion de regiones en tiempo real.
- Preprocesado en pipelines de generacion aumentada por recuperacion visual: aislar objetos antes de pasarlos a otros modelos de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ONNX ocupa 0,6 GB, por lo que la huella en memoria es moderada y compatible con GPUs de consumo.
- GPU recomendadas: al ser la variante small, cabe en GPUs de consumo como RTX 3060/4060 en adelante; para video de alta resolucion o lotes grandes conviene RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas con suficiente VRAM para el backbone y las activaciones (el dato exacto no esta confirmado en la informacion).
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Transformers.js para navegador, y potencialmente integraciones via Hugging Face Optimum; vLLM, llama.cpp, Ollama y TGI no aplican (son para modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sam2-hiera-small-ONNX (este) | no disponible (small) | Segmentacion promptable imagen/video | Apache 2.0 | ONNX | Hugging Face |
| facebook/sam2-hiera-small | no disponible (small) | Segmentacion promptable imagen/video | Apache 2.0 | PyTorch | Hugging Face |
| SAM 2 variantes base/large | mayores que small | Mayor precision, mayor coste | Apache 2.0 | PyTorch/ONNX | Hugging Face |
| SAM original (vit-h) | no disponible | Solo imagenes, sin video | Apache 2.0 | PyTorch | Hugging Face |

La comparativa cuantitativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion ONNX de un modelo de Meta; no se ha reentrenado ni ajustado, por lo que hereda todos los sesgos y errores del SAM 2 original.
- Riesgo de mascaras incorrectas en objetos ambiguos, oclusiones severas, texturas de bajo contraste o dominios muy distintos al de entrenamiento.
- No procesa texto ni mantiene conversaciones; no debe evaluarse como modelo linguistico.
- La segmentacion en video puede acumular deriva de mascara a lo largo de fotogramas largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `facebook/sam2-hiera-small` antes de uso comercial a gran escala.
- El repo tiene muy pocas descargas (14) y 0 likes en el momento de la consulta; su madurez y soporte comunitario son limitados.
- No se documentan en la informacion disponible los detalles de precision numerica de los pesos ONNX, lo que puede afectar a la reproducibilidad exacta respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-community/sam2-hiera-small-ONNX
- Modelo base: https://huggingface.co/facebook/sam2-hiera-small
- Organizacion onnx-community: https://huggingface.co/onnx-community
- Repositorio oficial de SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Paper de SAM 2: https://arxiv.org/abs/2408.00714
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://github.com/huggingface/transformers.js
