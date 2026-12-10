# spotnack/spotnackgen-sm8750-qnn

## Resumen

Spotnackgen-sm8750-qnn es una conversión del modelo de imagen a 3D TripoSG (VAST-AI-Research) para ejecutarse íntegramente en el NPU de un teléfono con Snapdragon 8 Elite (SM8750, Hexagon V79), sin conexión a servidores. Lo publica el autor spotnack como conjunto de ficheros que su aplicación móvil descarga para convertir una fotografía en una malla 3D en unos tres minutos. El paquete combina el transformer de difusión de TripoSG (1.440 millones de parámetros) compilado a binarios de contexto QNN, el decodificador VAE, el codificador de imagen DINOv2 ViT-Large en ONNX FP32 sobre CPU y el segmentador de fondo BiRefNet.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un ajuste fino, sino de un artefacto de despliegue para un SoC concreto. Los ficheros compilados para el NPU no cargan en otros chips, por lo que su utilidad fuera del Snapdragon 8 Elite es nula. El repositorio ocupa 11,3 GB y la versión actual (v3) descarga 5,2 GB repartidos en 30 ficheros con manifiesto y hashes SHA-256.

La arquitectura subyacente es la de TripoSG: un transformer de difusión sobre representación latente que genera una nube de puntos y la decodifica a malla mediante consultas al VAE. La licencia global es MIT, con la salvedad de que los binarios QNN los compila Qualcomm AI Hub a partir del modelo MIT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) sobre latentes 3D, con VAE decodificador y consulta de puntos; encoder de imagen DINOv2 ViT-Large |
| Parametros totales | 1.440 millones (transformer); VAE y encoder no cuantificados en el conteo publicado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de una imagen) |
| Tipos de cuantizacion | Pesos del NPU almacenados a 16 bits por el compilador QNN; DINOv2 y BiRefNet en ONNX FP32; u2net en FP32 |
| Idiomas soportados | no disponible (modelo de imagen a 3D, sin interfaz de texto) |
| Licencia | MIT (TripoSG, DINOv2 incluido en el release, BiRefNet); u2net Apache-2.0 |
| Formato de pesos | ONNX y binarios de contexto QNN (`.onnx`, `dit_chain.onnx`, directorios `head/`, `blk00/`…`blk20/`, `tail/`, `vae_post/`, `vae_query/`); manifiesto JSON con SHA-256 |

## Arquitectura y entrenamiento

El modelo base TripoSG es un generador de imagen a 3D basado en difusión sobre un espacio latente tridimensional. La canalización tiene cuatro etapas: DINOv2 ViT-Large extrae características de la imagen de entrada; BiRefNet elimina el fondo a 512 px; el transformer de difusión (1.440 millones de parámetros, 23 bloques fusionados en una única sesión `dit_chain.onnx`) genera el latente 3D mediante muestreo iterativo; y el VAE decodifica ese latente en una malla mediante una pasada latente más una consulta de puntos. El autor no proporciona detalles sobre los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO); esa información corresponde a la model card de VAST-AI/TripoSG y no se incluye aquí.

La innovación técnica de esta conversión es el despliegue: los 23 bloques del transformer se fusionan en una sola sesión QNN para minimizar la sobrecarga de llamadas al NPU, y el compilador de Qualcomm AI Hub almacena los pesos a 16 bits, lo que reduce el conjunto v3 a 2,7 GB frente a los 5,2 GB de la v2. El muestreo se ejecuta con 50 pasos y guía 7,0 (176 s) o con 25 pasos (menos de 2 minutos). DINOv2 y los segmentadores de fondo permanecen en CPU en FP32, de modo que el NPU solo ejecuta el transformer y el VAE.

## Capacidades

- Generación de mallas 3D a partir de una única imagen (image-to-3D) totalmente offline en el dispositivo.
- Segmentación y eliminación de fondo automática de la imagen de entrada (BiRefNet general a 512 px; u2net en la versión v2 para builds antiguos de la app).
- Extracción de características visuales con DINOv2 ViT-Large para condicionar la difusión.
- Muestreo configurable: 50 pasos con guía 7,0 para máxima calidad o 25 pasos para menor latencia.
- Ejecución en NPU Hexagon V79 con pesos a 16 bits, sin dependencia de red.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje; no es un modelo multimodal de texto.
- No dispone de modo thinking ni de salidas de audio o vídeo.

## Casos de uso

- Escaneo 3D desde el móvil para aficionados: el usuario fotografía un objeto sobre fondo liso y obtiene una malla en menos de tres minutos sin subir la imagen a ningún servidor, lo que preserva la privacidad del contenido.
- Prototipado rápido en diseño de producto: convertir bocetos o fotos de maquetas en mallas para iterar en herramientas de modelado, aprovechando que la calidad coincide con la canalización FP32 oficial en las cinco imágenes de prueba.
- Catalogación de inventario físico: digitalizar piezas pequeñas en almacén o museo con un teléfono de gama alta, generando mallas de referencia para fichas de catálogo sin infraestructura de GPU en la nube.
- Docencia y demostraciones de IA en el dispositivo: mostrar en un aula cómo un NPU ejecuta un modelo de difusión 3D completo, con la ventaja de que no requiere conectividad ni cuentas de servicio.
- Aplicaciones de realidad aumentada: generar un activo 3D a partir de una foto del entorno para colocarlo en una escena AR, con la latencia de 176 s como límite práctico para flujos asíncronos.
- Desarrollo de apps Android con requisitos de privacidad estrictos: integrar la conversión en una aplicación que no puede enviar imágenes a terceros, aceptando la restricción de hardware SM8750 y 16 GB de RAM.

## Benchmarks y rendimiento

El autor publica una validación de calidad frente a la canalización FP32 oficial ejecutada en GPU en la nube, sobre cinco imágenes de prueba:

| Metrica | Umbral exigido | Resultado |
|---|---|---|
| Chamfer / diagonal | ≤ 5,5e-3 | Pasa el umbral en las 5 imágenes |
| F-score | ≥ 0,917 | Pasa el umbral en las 5 imágenes |
| IoU | ≥ 0,958 | Pasa el umbral en las 5 imágenes |
| Tiempo de conversion (50 pasos, guia 7,0) | — | 176 s en Xiaomi 15 Ultra |
| Tiempo de conversion (25 pasos) | — | menos de 2 minutos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de imagen a 3D.

## Requisitos de hardware

- Chip: Snapdragon 8 Elite (SM8750, Hexagon V79) exclusivamente; los binarios QNN no cargan en otros SoC.
- RAM: 16 GB; la versión v2 retiene unos 6,8 GB para el NPU y la v3 mantiene un transformer más pequeño. Los teléfonos de 12 GB no están probados.
- Almacenamiento: 5,2 GB libres para los ficheros de la versión v3; la v2 con u2net ocupa 6,9 GB.
- GPU de escritorio: no aplica; el modelo está compilado para NPU móvil y no se distribuyen pesos en formato GGUF ni safetensors para inferencia en GPU.
- Despliegue: exclusivamente mediante la app Spotnack y su manifiesto `models_manifest.json`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 176 s con 50 pasos y guía 7,0; menos de 2 minutos con 25 pasos, medido en Xiaomi 15 Ultra.
- Throughput: no disponible más allá del tiempo por conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spotnackgen-sm8750-qnn | 1.440 M (transformer) | una imagen | NPU Snapdragon 8 Elite, offline | MIT | Hugging Face, repo de 11,3 GB |
| VAST-AI/TripoSG (base) | 1.440 M (transformer) | una imagen | GPU en la nube o local | MIT | Hugging Face y GitHub |
| Trellis (Microsoft) | no disponible en la informacion | una imagen | GPU | MIT | no disponible en la informacion |
| Rodin (Deemos) | no disponible en la informacion | una imagen o texto | servicio en la nube | propietaria | API comercial |

La comparación directa más útil es con TripoSG original: esta conversión reproduce su calidad (umbrales Chamfer, F-score e IoU) pero restringe el hardware a un único SoC. Frente a alternativas como Trellis o Rodin, la ventaja es la ejecución offline en el dispositivo y la licencia MIT; la desventaja es la ausencia de portabilidad y de soporte para texto a 3D.

## Limitaciones y advertencias

- Dependencia total del hardware: los binarios compilados no funcionan en ningún chip distinto del SM8750, lo que impide su uso en servidores, GPU de escritorio u otros móviles.
- Requisito de 16 GB de RAM; el comportamiento en dispositivos de 12 GB no está verificado.
- Calidad condicionada a la entrada: funciona mejor con un único objeto, completamente en el encuadre y sobre fondo liso.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento con objetos ambiguos, transparentes o reflectantes.
- Riesgo de alucinación geométrica inherente a la difusión 3D: la malla puede inventar partes ocultas o simplificar detalles no visibles en la foto.
- Licencia MIT para los pesos y el código, pero los binarios QNN los compila Qualcomm AI Hub; conviene revisar los términos de dicha compilación antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación externa es prácticamente inexistente.
- No se ofrecen pesos en safetensors ni GGUF, lo que limita la reutilización fuera de la app Spotnack.

## Enlaces

- Hugging Face: https://huggingface.co/spotnack/spotnackgen-sm8750-qnn
- Modelo base TripoSG: https://huggingface.co/VAST-AI/TripoSG
- Repositorio TripoSG: https://github.com/VAST-AI-Research/TripoSG
- App Spotnack: https://github.com/spotnack
- BiRefNet (release v1): https://github.com/ZhengPeng7/BiRefNet/releases/tag/v1
- rembg (u2net): https://github.com/danielgatis/rembg
