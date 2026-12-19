# Sri-akshat5/Ageify

## Resumen

Ageify es un paquete de modelos ONNX orientado a la estimacion de edad facial y a la evaluacion de umbrales de edad minima, distribuido por el desarrollador Sri-akshat5. No es un clasificador de imagenes al uso: agrupa varios modelos especializados (deteccion de rostro, 68 puntos faciales, regresion de edad con MiVOLO v2, InsightFace genderage y un regresor residual propio) que deben orquestarse mediante el motor de inferencia del proyecto, disponible en su repositorio de GitHub.

El objetivo es ofrecer una alternativa autoalojada y centrada en la privacidad frente a APIs de verificacion de edad en la nube, con soporte para imagen individual y agregacion de multiples fotogramas de webcam. El pipeline incluye controles de calidad (desenfoque, brillo, encuadre), alineacion por roll, test-time augmentation con volteo horizontal y agregacion por mediana ponderada por calidad sobre cinco fotogramas.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo una licencia compuesta mixta. La model card declara un error absoluto medio (MAE) de referencia de 4,23 anos, aunque no se especifican los detalles del conjunto de evaluacion. Su relevancia actual radica en la demanda creciente de verificacion de edad conforme a normativas de proteccion de menores, con la ventaja de que el procesamiento no requiere salida de datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo: CNN de deteccion facial (`CustomFaceDetectorCNN`), CNN de 68 landmarks (`CustomLandmarkCNN`), regresor residual (`CustomResNet18Age`), MiVOLO v2 (multi-input rostro + cuerpo) e InsightFace `buffalo_l` genderage |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (entrada de imagen; sin idiomas declarados) |
| Licencia | Mixta por componente (`mixed-component-licenses`), con enlace a terminos en la model card |
| Formato de pesos | ONNX (con ficheros externos `.onnx.data` asociados) |

## Arquitectura y entrenamiento

Ageify combina cinco componentes con responsabilidades separadas. La deteccion de rostro usa una CNN propia entrenada desde cero sobre WIDER FACE; la prediccion de 68 landmarks emplea otra CNN propia entrenada sobre datos de puntos faciales de 68 marcas; y el regresor de respaldo `CustomResNet18Age` se entrena desde cero sobre AgeDB y UTKFace. El componente principal de estimacion es MiVOLO v2 en formato ONNX, que procesa simultaneamente el fotograma completo y el recorte facial para aprovechar informacion de rostro y cuerpo. InsightFace `buffalo_l` (modelo genderage) actua como ensemble secundario para estimaciones de 12 anos o mas cuando se cumplen condiciones de alineacion y elegibilidad.

El pipeline de inferencia aplica puertas de calidad (varianza laplaciana para desenfoque, comprobaciones de brillo y encuadre), alineacion por roll a partir de las coordenadas oculares de los landmarks, test-time augmentation con volteo horizontal y agregacion de cinco fotogramas de webcam mediante mediana ponderada por calidad. La model card no detalla el numero de tokens ni el volumen exacto de datos de entrenamiento de los modelos propios, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de vision). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de un unico rostro por imagen con comprobaciones de calidad previas (desenfoque, brillo, encuadre).
- Prediccion de 68 puntos faciales y alineacion por roll basada en coordenadas oculares.
- Regresion numerica de edad facial (`estimatedAge`) y asignacion a 13 grupos de edad: `0-2`, `3-7`, `8-12`, `13-17`, `18-21`, `22-25`, `26-30`, `31-35`, `36-40`, `41-45`, `46-50`, `51-60` y `61+`.
- Indicador de confianza de runtime (la model card advierte que no es necesariamente una probabilidad calibrada).
- Evaluacion opcional de umbral de edad minima con decisiones `VERIFIED`, `PASS`, `FAIL`, `RETRY_REQUIRED` y `ALTERNATIVE_VERIFICATION_REQUIRED`.
- Agregacion multi-fotograma para entradas de webcam (cinco fotogramas, mediana ponderada por calidad).
- Test-time augmentation con volteo horizontal.
- Inferencia autoalojada sin API en la nube, con enfoque en privacidad.
- Integracion mediante API REST (`POST /api/v1/verify-age`) y descarga de pesos con `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a un modelo de vision).

## Casos de uso

- Verificacion de edad en plataformas con requisitos de edad minima: el pipeline acepta una imagen o fotogramas de webcam, estima la edad y compara con el umbral solicitado, devolviendo `PASS`, `FAIL` o `ALTERNATIVE_VERIFICATION_REQUIRED` cuando la evaluacion es inconcluyente.
- Control de acceso a contenido restringido en aplicaciones autoalojadas: al ejecutarse en infraestructura propia con ONNX Runtime, los datos biometricos no salen del entorno del operador, lo que encaja con requisitos de privacidad.
- Kioscos y puntos de venta con verificacion de edad en tienda: la agregacion de cinco fotogramas y las puertas de calidad reducen falsos rechazos por desenfoque o mala iluminacion en capturas de camara en vivo.
- Moderacion de contenido generado por usuarios: integracion del endpoint REST en un pipeline backend para marcar imagenes con personas que podrian ser menores y activar revision humana.
- Investigacion en estimacion de edad facial: el paquete permite comparar el regresor de respaldo (`CustomResNet18Age`) con MiVOLO v2 e InsightFace sobre el mismo pipeline de preprocesado y alineacion.
- Evaluacion de calidad de captura en aplicaciones de vision: los modulos de deteccion, landmarks y comprobaciones de desenfoque y brillo pueden reutilizarse como etapa previa en otros flujos de reconocimiento facial.
- Despliegue en entornos con conectividad limitada: al ser un paquete ONNX de 0,2 GB descargable y ejecutable localmente, es viable en instalaciones sin acceso a APIs externas.

## Benchmarks y rendimiento

La model card incluye una insignia con el valor "Benchmark MAE 4.23 years". No se especifican el conjunto de evaluacion, el protocolo ni comparaciones con otros modelos en la informacion disponible.

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| MAE (error absoluto medio) | 4,23 anos | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el paquete completo ocupa unos 0,2 GB en disco, por lo que la huella en memoria deberia ser reducida, pero no se documentan cifras.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, es compatible con CPU y con GPU mediante los execution providers correspondientes (CUDA, DirectML, etc.), aunque no se detallan configuraciones probadas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del paquete, pero no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime (libreria `onnx`), servidor FastAPI/uvicorn del proyecto (`uvicorn app.main:app --host 0.0.0.0 --port 8000`), descarga de pesos con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el propio paquete integra MiVOLO v2 ONNX (Sam-Apostel/mivolo-v2-age-onnx) e InsightFace `buffalo_l` genderage como componentes, pero no se aportan metricas comparativas entre ellos ni frente a otros estimadores de edad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ageify (paquete) | no disponible | no aplica | MAE 4,23 anos (conjunto no especificado) | Mixta por componente | Hugging Face + GitHub |
| MiVOLO v2 ONNX | no disponible | no aplica | no disponible | no disponible | Hugging Face (Sam-Apostel/mivolo-v2-age-onnx) |
| InsightFace `buffalo_l` genderage | no disponible | no aplica | no disponible | no disponible | Incluido en el paquete |

## Limitaciones y advertencias

- La model card advierte explicitamente de que `VERIFIED` no establece la edad legal ni la identidad de la persona.
- El indicador `confidence` es una medida de runtime y no necesariamente una probabilidad calibrada; no debe interpretarse como tal en decisiones automatizadas.
- Las decisiones (`PASS`, `FAIL`, `RETRY_REQUIRED`, `ALTERNATIVE_VERIFICATION_REQUIRED`) las produce la aplicacion Ageify, no los modelos ONNX individuales; descargar solo los pesos no implementa el pipeline completo.
- Los ficheros `.onnx.data` externos deben mantenerse junto a sus grafos ONNX correspondientes; su ausencia rompe la carga.
- La licencia es mixta por componente y remite a los terminos de la model card; es necesario revisar las condiciones de cada componente (incluidos MiVOLO v2 e InsightFace) antes de un uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica a regresion) ni limitaciones de contexto o idioma en la informacion disponible.
- No se especifican el conjunto de evaluacion del MAE ni el numero de parametros, lo que dificulta reproducir o comparar el rendimiento declarado.
- Para despliegues reproducibles, la model card recomienda fijar la revision del repositorio a un commit concreto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Sri-akshat5/Ageify
- Repositorio GitHub: https://github.com/Sri-Akshat5/Ageify
- Ficheros del modelo: https://huggingface.co/Sri-akshat5/Ageify/tree/main
- Terminos de licencia: https://huggingface.co/Sri-akshat5/Ageify#license--model-terms
- Perfil del desarrollador: https://www.linkedin.com/in/sriakshat5/
- MiVOLO v2 ONNX (componente): https://huggingface.co/Sam-Apostel/mivolo-v2-age-onnx
