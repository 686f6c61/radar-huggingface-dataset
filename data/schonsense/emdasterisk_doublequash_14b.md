# schonsense/emdasterisk_doublequash_14B

## Resumen

emdasterisk_doublequash_14B es un ajuste fino del modelo schonsense/emdasterisk_go_home_14B, que a su vez deriva de Ministral 14B (Mistral). Lo desarrolla el usuario schonsense, un autor independiente que publica en Hugging Face. El objetivo declarado del ajuste es corregir el exceso de marcado (mark-up) en las respuestas del modelo: segun la model card, se ha entrenado on-policy contra una funcion de perdida IPO (Identity Preference Optimization) para que deje de producir "todo el dichoso marcado". Fuera de ese cambio, el modelo se presenta como "fully base", es decir, sin otras modificaciones sustanciales respecto a su base.

El modelo tiene 13.945.031.680 parametros (aproximadamente 14B) y se distribuye en formato safetensors con la libreria transformers, con un tamano de repositorio de 55,8 GB. Esta etiquetado como image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto, y su licencia es Apache 2.0. El pipeline conversacional y la compatibilidad con endpoints lo hacen desplegable en infraestructura estandar de transformers.

La relevancia de este modelo es acotada: se trata de un experimento de alineacion de nicho (reducir mark-up) sobre una base multimodal de 14B, con muy poca traccion en la comunidad (78 descargas y 0 likes en el momento de la consulta). No hay datos publicados de benchmarks ni de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Ministral 14B |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 55,8 GB |
| Modelo base | schonsense/emdasterisk_go_home_14B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de tipo image-text-to-text, heredada de Ministral 14B a traves de la cadena de ajustes emdasterisk_go_home_14B. La model card no detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion, codificador visual), por lo que esos datos no estan disponibles.

El entrenamiento especifico de este ajuste consiste en un entrenamiento on-policy contra una perdida IPO (Identity Preference Optimization), cuyo proposito declarado es eliminar el exceso de marcado en las respuestas generadas. La model card indica que el resto del modelo permanece como base, sin otras modificaciones. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado.
- Procesamiento de entrada imagen-texto (image-text-to-text), con capacidad multimodal de entrada.
- Reduccion de mark-up en las respuestas gracias al ajuste IPO, orientado a salidas mas limpias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible; la model card no las menciona.

## Casos de uso

- Generacion de texto limpio en interfaces de chat: el ajuste IPO reduce el mark-up excesivo, lo que resulta util cuando la salida se renderiza en clientes que no interpretan Markdown o cuando se busca texto plano para correo, SMS o mensajeria.
- Preprocesado de respuestas para pipelines de datos: al producir menos marcado, las salidas son mas faciles de parsear y postprocesar en sistemas de extraccion de informacion.
- Prototipado de asistentes multimodales: la entrada image-text-to-text permite experimentar con descripcion de imagenes y preguntas sobre contenido visual en entornos de investigacion.
- Evaluacion de tecnicas de alineacion: sirve como caso de estudio de entrenamiento on-policy con perdida IPO aplicado a un problema concreto (exceso de formato), util para investigadores que comparan metodos de preferencia.
- Base para ajustes posteriores: al ser "fully base" salvo por el cambio de formato, puede servir como punto de partida para fine-tunes especificos con licencia Apache 2.0.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible y el formato safetensors facilitan su servicio en infraestructura estandar de transformers para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 28 GB solo para pesos (14B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 32-40 GB.
- Cuantizacion a 8 bits: alrededor de 14 GB de pesos, viable en GPUs de 24 GB con margen ajustado.
- Cuantizacion a 4 bits: alrededor de 7-8 GB de pesos, viable en GPUs consumer de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) para 8 bits o FP16 con offloading; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y similares con cuantizacion; en FP16 completo requiere GPUs profesionales o multi-GPU.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para serving; llama.cpp/Ollama solo si existen conversiones GGUF, que no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emdasterisk_doublequash_14B | ~14B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, 78 descargas |
| Ministral 14B (base de referencia) | ~14B | no disponible | No documentado en esta ficha | Licencia Mistral (no confirmada aqui) | Hugging Face / Mistral |
| emdasterisk_go_home_14B (modelo base directo) | ~14B | no disponible | Si (segun cadena de ajustes) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste se centra en reducir mark-up; no hay evidencia publicada de que mejore razonamiento, codigo o matematicas respecto a su base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 14B; no se documentan mitigaciones especificas.
- No se especifican idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar cargas con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de la cadena de modelos base (Ministral) antes de produccion, ya que la model card no la detalla.
- Traccion muy baja en la comunidad (78 descargas, 0 likes) y ausencia de benchmarks: no se recomienda para produccion sin evaluacion propia.
- El autor no publica detalles de dataset ni de hiperparametros del entrenamiento IPO, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/schonsense/emdasterisk_doublequash_14B
- Modelo base directo: https://huggingface.co/schonsense/emdasterisk_go_home_14B
- Imagen de portada citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6317d4867690c5b55e61ce3d/OlVN3U2yMouQSwMAhg6LR.png
- Segunda imagen citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6317d4867690c5b55e61ce3d/KUopd5YZLjiOTrjLNXFvd.png
