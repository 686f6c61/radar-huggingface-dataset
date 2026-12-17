# SkyWorldAI/Sky-Image-Base

## Resumen

Sky Image Base es un modelo de generacion de imagenes por difusion desarrollado por SkyWorldAI (Sky World AI), entrenado desde cero con pesos propios y sin reutilizar pesos de otros modelos de imagen. Se trata de un modelo extremadamente pequeno, de 14,7 millones de parametros, disenado para generar imagenes de 64x64 pixeles de estilo caricatura simple.

El modelo cubre 12 sujetos concretos: nube de cielo, estrellas nocturnas, atardecer, luna, gato, perro, casa, arbol, manzana, coche, flor y cohete. No es un modelo de proposito general ni fotorrealista; el propio autor lo describe como un punto de partida de su linea de modelos de imagen, con la intencion de crecer version a version.

Su relevancia actual es limitada desde el punto de vista de produccion, pero resulta interesante como ejemplo de entrenamiento from-scratch de un modelo de difusion a escala reducida, util para experimentacion educativa, prototipado de pipelines de difusion y estudio de arquitecturas minimas. La licencia MIT facilita su uso y modificacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (diffusion model), detalles de la red no disponibles |
| Parametros totales | 14,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (generacion de imagen; prompts presumiblemente en ingles, no confirmado) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio figura con 0.0 GB, sin ficheros de pesos publicados) |
| Resolucion de salida | 64x64 pixeles |
| Sujetos soportados | 12: sky cloud, night stars, sunset, moon, cat, dog, house, tree, apple, car, flower, rocket |

## Arquitectura y entrenamiento

El autor indica que el modelo es un modelo de difusion entrenado desde cero ("built from scratch — our own weights, no other image model inside"). No se especifica en la model card el tipo concreto de red (por ejemplo, U-Net o transformer de difusion), el esquema de ruido, el scheduler, el numero de pasos de entrenamiento ni la composicion del dataset. Tampoco se documenta si hubo tecnicas de condicionamiento textual como CLIP o T5, ni el mecanismo exacto de guiado por prompt.

Lo unico verificable es la escala: 14,7 M de parametros y salida de 64x64. Con ese presupuesto de parametros y resolucion, el modelo esta en la categoria de difusion minima, muy por debajo de los modelos de imagen habituales (que suelen ir de cientos de millones a miles de millones de parametros). No hay informacion sobre el numero de tokens de entrenamiento, el dataset ni si se aplico algun tipo de ajuste fino o RLHF (en generacion de imagen, equivalentes como DPO o fine-tuning preferencial).

## Capacidades

- Generacion de imagenes de 64x64 pixeles en estilo caricatura simple.
- Cobertura de 12 sujetos cerrados: nube de cielo, estrellas nocturnas, atardecer, luna, gato, perro, casa, arbol, manzana, coche, flor y cohete.
- Entrenamiento from-scratch con pesos propios, sin dependencia de pesos de terceros.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking ni razonamiento multi-paso.
- No se documenta soporte multilingue ni condicionamiento textual avanzado.
- No se documenta soporte de imagen a imagen, inpainting, control de composicion ni edicion.

## Casos de uso

- Prototipado educativo de difusion: el modelo sirve para estudiar como funciona un pipeline de difusion minimo (14,7 M de parametros, 64x64) en entornos de aprendizaje o talleres, ya que su tamano permite entrenar y ejecutar en hardware muy modesto.
- Generacion de iconos y sprites basicos: los 12 sujetos cubiertos (gato, perro, casa, arbol, cohete, etc.) permiten producir miniaturas de estilo caricatura para prototipos de juego o interfaces, siempre que se acepte la resolucion de 64x64 y el estilo simple.
- Pruebas de integracion de pipelines de generacion: util para validar el cableado de un pipeline de difusion (carga de pesos, scheduler, denoising loop) antes de migrar a un modelo mayor de la misma familia.
- Experimentacion con fine-tuning: al ser MIT y de escala reducida, es un candidato comodo para probar tecnicas de ajuste fino (LoRA, DreamBooth simplificado) sobre un dataset propio de 12 clases o similar, con coste de computo minimo.
- Generacion de datos sinteticos de baja resolucion: puede emplearse para crear conjuntos de imagenes etiquetadas por sujeto (caricaturas de 64x64) destinados a entrenar clasificadores o modelos auxiliares.
- Demostracion de modelos from-scratch: como ejemplo de linea de investigacion propia de un laboratorio, sirve para ilustrar el proceso de construir un modelo de imagen sin reutilizar pesos de terceros en charlas o articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas cuantitativas (FID, IS, CLIP score ni evaluaciones humanas) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 14,7 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer; en precision completa (fp32) los pesos ocupan aproximadamente 59 MB, por lo que la VRAM necesaria es minima (del orden de cientos de MB incluyendo activaciones y buffers a 64x64).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en iGPU y CPU.
- Opciones de despliegue: no se documentan integraciones concretas; al ser un modelo de difusion de escala minima, seria desplegable mediante scripts de PyTorch/Diffusers si se publican los pesos en formato compatible, o mediante ONNX Runtime. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI (estas herramientas estan orientadas a LLM, no a difusion).
- Latencia y throughput estimados: no disponibles. Con 14,7 M de parametros y 64x64, la inferencia seria muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas suficientes para una comparativa rigurosa. A modo orientativo, se compara con modelos de difusion de referencia de escala muy superior:

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Sky Image Base | 14,7 M | 64x64 | MIT | Repositorio con 0.0 GB (sin pesos publicados) |
| Stable Diffusion 1.5 | ~860 M (U-Net) | 512x512 | CreativeML OpenRAIL-M | Publicado |
| SDXL-Turbo | ~2,6 B (U-Net) | 512x512 a 1024x1024 | CreativeML OpenRAIL++-M | Publicado |

La comparativa no es homogenea: Sky Image Base opera en una escala y resolucion muy inferiores y con un vocabulario visual de 12 sujetos, por lo que no compite en calidad ni en generalidad con los modelos citados. No hay modelos comparables de 14,7 M y 64x64 con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es "very small and simple": genera formas caricaturescas basicas, no imagenes fotorrealistas, y no se parece a Sky Image v1.
- Cobertura cerrada de 12 sujetos: cualquier prompt fuera de esa lista probablemente produzca resultados pobres o no significativos.
- Resolucion muy baja (64x64), insuficiente para la mayoria de aplicaciones reales de imagen.
- El repositorio figura con 0.0 GB y sin ficheros de pesos visibles, por lo que la disponibilidad real de los pesos no esta confirmada; conviene verificar antes de planificar su uso.
- No hay informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad; al ser un modelo de juguete, el riesgo de alucinacion visual o artefactos es alto.
- La licencia MIT permite uso comercial sin restricciones, pero la ausencia de pesos publicados y de documentacion tecnica limita su aplicabilidad en produccion.
- No se documenta el idioma de los prompts ni el mecanismo de condicionamiento textual, lo que anade incertidumbre sobre como controlar la generacion.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Image-Base
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
