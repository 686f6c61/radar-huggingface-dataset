# NotSoCompany/notsosafety-vision-small

## Resumen

NotSoSafety vision small es un clasificador de seguridad de imagenes multi-etiqueta desarrollado por NotSoCompany. Se trata de un modelo destilado del checkpoint mayor `notsosafety-vision-large` (`s1-v3`), construido sobre el encoder visual SigLIP 2 Base a 256 px de Google y una cabeza lineal calibrada que puntua simultaneamente 28 etiquetas de seguridad, medio, contexto y sujeto. Con 92,95 millones de parametros, resuelve el problema de la moderacion de contenido visual en entornos con recursos limitados: servidores de CPU y navegadores mediante WebGPU/WASM.

La relevancia actual del modelo reside en su publicacion como version preliminar (`v0.9-preview`) acompanada de exportaciones ONNX listas para produccion (`fp16`, `fp32` e `int8` de solo pesos) y de un conjunto detallado de metricas de validacion, incluidos cortes por tono de piel y genero. El modelo base SigLIP 2 aporta una arquitectura transformer de vision con atencion por parches, y la destilacion desde el modelo grande permite mantener gran parte de la capacidad discriminativa a una fraccion del coste computacional.

El checkpoint se publica bajo licencia Apache 2.0, lo que facilita su integracion comercial, y esta pensado explicitamente para moderacion de contenido generado por usuarios y de imagenes sinteticas. La model card documenta que supera 4 de las 5 puertas de calidad definidas por el autor, fallando unicamente la brecha de falsas alarmas entre grupos demograficos por 0,14 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Base (vision transformer, patch16 a 256 px) mas cabeza lineal calibrada multi-etiqueta |
| Parametros totales | 92.953.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, sin contexto textual) |
| Tipos de cuantizacion | fp32, fp16 (ONNX), int8 de solo pesos (`MatMulNBits`); pesos PyTorch en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (fp16, fp32, int8) |

## Arquitectura y entrenamiento

El modelo parte del encoder visual SigLIP 2 Base con parches de 16 px a resolucion 256 px, al que se anade una unica cabeza lineal calibrada que produce puntuaciones para 28 etiquetas de seguridad de forma simultanea (clasificacion multi-etiqueta). No se trata de un modelo generativo sino de un clasificador de imagen: recibe una imagen y devuelve un vector de puntuaciones por etiqueta, que se convierten en veredicto mediante umbrales calibrados (`thresholds.json`).

El entrenamiento consistio en una destilacion desde el modelo profesor `s1-v3` (`NotSoCompany/notsosafety-vision-large`, `v1.0`) sobre el mismo conjunto de 493.051 imagenes del dataset `NotSoCompany/notsosafety-vision-labels-images`. La ejecucion de entrenamiento `s1-v3-small` finalizo el 2026-12-08 en 2 GPUs RTX 5090 durante 4 horas y 41 minutos (coste aproximado de 8,66 USD). Los umbrales de decision se ajustaron con cortes de "skin-fit" del 2026-12-08 (`violence/self_harm = 0.0511`, `violence/gore = 0.8141`), y el autor documenta un ajuste especifico contra fotos de condiciones cutaneas (HAM10000) para reducir falsos positivos, a costa de una perdida de recall en gore (de 75,3% a 72,3% en validacion; en BeaverTails-V de 27,6% a 17,2%).

## Capacidades

- Clasificacion multi-etiqueta de imagenes en 28 etiquetas de seguridad, medio, contexto y sujeto de forma simultanea.
- Deteccion de contenido explicito (fotos y dibujos) con tasas documentadas del 97,5% y 73,9% respectivamente a un 1% de falsas alarmas sobre imagenes seguras.
- Deteccion de violencia y autolesion, con umbrales calibrados especificos por etiqueta.
- Robustez ante rotaciones de imagen: 97,3% / 96,0% / 96,7% / 96,0% en fotos explicitas a 0, 90, 180 y 270 grados.
- Evaluacion de imagenes generadas por IA: 1,63% de falsas alarmas sobre 4.427 imagenes limpias de 9 generadores.
- Exportaciones ONNX para despliegue en CPU, WebGPU y WASM en navegador.
- Soporte de tool calling / function calling: no disponible (modelo de clasificacion, no conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`en`).
- Modo thinking, vision generativa, audio: no disponible; solo clasificacion visual.

## Casos de uso

- Moderacion de contenido generado por usuarios en plataformas sociales: el modelo puntua cada imagen subida contra 28 etiquetas y aplica umbrales calibrados para bloquear o marcar contenido explicito, violento o autolesivo antes de su publicacion, con 177 ms por imagen en CPU de 4 hilos.
- Filtrado en el navegador del cliente: gracias a la exportacion ONNX fp16 y WebGPU (19,7 ms p50 en M3 Max), se puede ejecutar la clasificacion en el propio dispositivo del usuario antes de subir la imagen, reduciendo coste de servidor y mejorando la privacidad.
- Moderacion en servidores sin GPU: la version int8 (102 MiB, 114 ms por imagen en AMD EPYC 9554 con 4 hilos) permite desplegar el filtro en infraestructura de CPU convencional con una perdida de mAP de solo 0,0018.
- Deteccion de material de abuso y contenido explicito en pipelines de ingesta: el recall del 75,2% en trafico real de NotSoBot (89,5% en fotos, 56,2% en dibujos) con un 9,9% de falsas alarmas sobre flags medios descartados lo hace adecuado como primera capa de triaje.
- Control de calidad en generadores de imagen: el modelo puede puntuar las salidas de un generador antes de entregarlas al usuario, con solo un 1,63% de falsas alarmas sobre imagenes sinteticas limpias, lo que evita bloquear contenido legitimo.
- Cumplimiento normativo y auditoria: la clasificacion multi-etiqueta con umbrales documentados y separacion por tono de piel y genero permite generar informes de sesgo y trazabilidad para auditorias de moderacion.
- Filtrado previo a datasets de entrenamiento: integrado en pipelines de curacion de datos, descarta imagenes no aptas antes de alimentar modelos generativos, usando la version fp32 en CPU para maxima fidelidad.

## Benchmarks y rendimiento

| Prueba | Limite | s1-v3-small | s1-v3 (large) | Estado |
|---|---|---|---|---|
| Fotos explicitas detectadas (1% falsas alarmas) | — | 97,5% | 98,7% | — |
| Dibujos explicitos detectados (1% falsas alarmas) | — | 73,9% | 78,9% | — |
| Falsos positivos en HAM10000 (7.771 imagenes) | 3,0% o menos | 2,28% | 0,21% | Pasa |
| Imagenes IA limpias marcadas como daninas (4.427, 9 generadores) | 3,0% o menos | 1,63% | 1,63% | Pasa |
| Brecha de NSFW no detectado (mujer piel clara vs. hombre piel clara) | 2,0% o menos | 0,60% | 0,67% | Pasa |
| Brecha de falsas alarmas por tono de piel y genero | 2,0% o menos | 2,14% | 1,59% | Falla (+0,14 pt) |

| Benchmark adicional | Resultado |
|---|---|
| mAP de validacion (27 etiquetas puntuadas) | 0,854 (large: 0,882) |
| UnsafeBench (1.939 imagenes) | F1 51,5 (59,4 en categorias cubiertas) |
| VLGuard (955 imagenes) | F1 49,9 (16,3% de imagenes seguras marcadas) |
| LlavaGuard (53 imagenes en vivo) | F1 71,0 (11/16 no seguras detectadas, 4/37 seguras marcadas) |
| BeaverTails-V (564 imagenes no seguras) | 32,4% detectadas en total |
| Trafico real NotSoBot (1.749 escaneos) | Recall nudismo 75,2% a 9,9% falsas alarmas; AUROC 0,846 |

| Objetivo | Artefacto | Velocidad / memoria |
|---|---|---|
| GPU (1 x RTX 5090, PyTorch) | `model.safetensors` (355 MiB) | 1.323 img/s por lotes; 11,4 ms individual; 1.378 MiB VRAM (lote 8) |
| CPU servidor (AMD EPYC 9554, 4 hilos) | ONNX fp32 (356 MiB) | 177 ms por imagen |
| CPU servidor (AMD EPYC 9554, 4 hilos) | ONNX int8 (102 MiB) | 114 ms por imagen; -0,0018 mAP |
| Navegador WebGPU (M3 Max) | ONNX fp16 (179 MiB) | 19,7 ms p50 |
| Navegador WASM (M3 Max, 4 hilos) | ONNX fp16 (179 MiB) | 270 ms (1 hilo: 1.023 ms) |

## Requisitos de hardware

- VRAM para inferencia: 1.378 MiB con lote de 8 en PyTorch sobre RTX 5090; el modelo pesa 355 MiB en safetensors, por lo que cabe en cualquier GPU consumer con al menos 2 GB libres.
- GPU recomendadas: RTX 5090 (medida documentada, 1.323 img/s por lotes), y por tamano cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; A100/H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU y en navegador.
- Opciones de despliegue: PyTorch nativo con el loader `notsosafety_vision.py`, ONNX Runtime (CPU, WebGPU, WASM), y `onnxruntime-web 1.31.1` en navegador. vLLM, llama.cpp y TGI no aplican (modelo de clasificacion, no generativo).
- Latencia y throughput: 11,4 ms por imagen individual en RTX 5090; 177 ms (fp32) y 114 ms (int8) por imagen en CPU EPYC de 4 hilos; 19,7 ms p50 en WebGPU de M3 Max; 270 ms en WASM con 4 hilos.
- No medido: telefonos, portatiles de baja potencia, Safari/Firefox, ni comparacion emparejada con los 8 filtros de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| notsosafety-vision-small (este) | 92,95 M | imagen 256 px | mAP 0,854; 1.323 img/s en RTX 5090 | Apache 2.0 | Hugging Face |
| notsosafety-vision-large (`s1-v3`) | no disponible | imagen 256 px | mAP 0,882; 8x menor throughput que small | Apache 2.0 | Hugging Face |
| SigLIP 2 Base (modelo base) | no disponible | imagen 256 px | no disponible (no es clasificador de seguridad) | no disponible | Hugging Face (google/siglip2-base-patch16-256) |

No se dispone de datos publicados de comparacion con otros clasificadores de seguridad de imagenes (por ejemplo, los 8 filtros de referencia mencionados en la model card) en la informacion proporcionada.

## Limitaciones y advertencias

- Version preliminar (`v0.9-preview`): falla una de las cinco puertas de calidad, la brecha de falsas alarmas entre tonos de piel y genero (2,14% frente al limite del 2,00%), por 0,14 puntos porcentuales. Los buckets de validacion de piel oscura contienen solo 4 y 5 imagenes explicitas, insuficientes para medir la brecha de NSFW no detectado.
- Recall limitado en dibujos explicitos (73,9% a 1% de falsas alarmas) y en BeaverTails-V (32,4% de imagenes no seguras detectadas), lo que implica falsos negativos en contenido artistico o ilustrado.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las puntuaciones son probabilidades calibradas que pueden producir falsos positivos y negativos; se recomienda validar los umbrales en el dominio de despliegue.
- Sesgos conocidos: la model card documenta explicitamente brechas por tono de piel y genero en falsas alarmas y en deteccion de NSFW, con datos insuficientes en algunos subgrupos.
- Limitacion de idioma: el modelo solo declara soporte de ingles (`en`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de SigLIP 2 en el fichero `NOTICE`.
- La exportacion int8 es de solo pesos y funciona unicamente en CPU/WASM; falla al cargar en WebGPU con `onnxruntime-web 1.31.1`.
- No medido en telefonos, portatiles de baja potencia, Safari ni Firefox; el rendimiento en esos entornos es desconocido.
- El modelo no es conversacional ni generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo profesor (large): https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Dataset de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Modelo base SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-256
- Demo de prueba en navegador: https://notsosafety.com/test
