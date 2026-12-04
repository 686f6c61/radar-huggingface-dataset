# SarthakRawool/FastH3-Omni-8-Step-V1-MLX-4bit-LowMem

## Resumen

FastH3 Omni 8-Step V1 MLX 4-bit (low memory) es una conversión cuantizada a 4 bits para Apple Silicon del modelo FastVideo-FastH3-Omni-8-Step-V1, a su vez un derivado de MiniMax H3. Se trata de un modelo generativo multimodal de vídeo con audio sincronizado, condicionado por referencias: acepta un prompt de texto junto con referencias ordenadas de imagen, vídeo y audio, y produce un clip de vídeo con sonido coherente. El autor de esta conversión es SarthakRawool, que la publica como parte del proyecto Shuttrr, una aplicación de generación para Macs con chip de Apple.

El interés de esta ficha radica en que permite ejecutar un modelo de vídeo-audio de gran tamano en hardware de consumo de Apple, algo que las versiones densas en precisión completa no permiten. La cuantización reduce el transformer a 4 bits en las capas de atención y feed-forward (grupo 64), mantiene el codificador de texto en 8 bits y conserva sin modificar los VAE de vídeo y audio, el torre de visión y el decodificador de detalle 2x. El resultado es un repositorio de unos 61 GB que, según las mediciones del autor, genera clips de 124 fotogramas (5,2 s) con un pico de memoria de 16,5 GB en un Mac Studio M5 Max de 64 GB.

La relevancia es doble: por un lado demuestra que es viable la inferencia de modelos de difusión de vídeo de gran escala en Apple Silicon mediante MLX y streaming desde SSD; por otro, arrastra una licencia comunitaria de MiniMax H3 con restricciones territoriales severas que excluyen la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, lo que limita enormemente su uso en el contexto espanol y europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion transformer multimodal (MiniMax H3) con atencion y feed-forward cuantizados, VAE de video y audio, torre de vision y codificador de texto Qwen3-VL-32B de 50 capas |
| Parametros totales | no disponible (repositorio de 65,1 GB; contenido funcional ~61 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (124 fotogramas por clip; hasta 12 referencias) |
| Tipos de cuantizacion | 4 bits grupo 64 en atencion y feed-forward del transformer; 8 bits en modulacion, gate y text embedder; resto en precision original |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (license_name: minimax-h3-community), con restricciones territoriales |
| Formato de pesos | safetensors (libreria MLX), un archivo por bloque en `transformer/` |

## Arquitectura y entrenamiento

El modelo es una difusion transformer condicionada por referencias (ref2va) construida sobre MiniMax H3. El pipeline combina un transformer de difusion con atencion y feed-forward cuantizados a 4 bits, un codificador de texto Qwen3-VL-32B de 50 capas (arquitectura Apache-2.0) que procesa el prompt y las referencias, un VAE de video y otro de audio para la decodificacion final, una torre de vision para las imagenes de referencia y un decodificador de detalle 2x (MiniMax-H3-X2-Detail-v1) que duplica la resolucion del clip generado. La generacion es de 8 pasos, lo que reduce el coste de inferencia frente a los esquemas de decodificacion mas largos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable de esta conversion concreta es la cuantizacion selectiva por componentes (4 bits en las capas dominantes, 8 bits en las sensibles) combinada con streaming del transformer desde el SSD, lo que permite que la generacion necesite entre 6 y 22 GB de memoria segun el modo. El autor menciona tambien un kernel VSA y una reutilizacion aproximada de K/V de referencia (opt-in) que acelera la inferencia a costa de pequenas variaciones en la imagen.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado (text-to-audio-video).
- Generacion condicionada por referencias ordenadas: hasta 9 imagenes, 3 videos y 3 clips de audio, 12 referencias en total, con etiquetas tipo `<Picture 1>` en el prompt.
- Reference-to-video: las referencias se colocan antes de las filas objetivo para condicionar la escena, la accion y el estilo.
- Salida de video con resolucion nativa de 704x1280 o mitad de resolucion (352x640) con decodificador 2x.
- Clips de 124 fotogramas (5,2 s) por generacion en la configuracion medida.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado de video generativo en Mac: un estudio pequeno puede generar clips de 5 segundos con audio en un Mac Studio de 64 GB sin depender de GPUs en la nube, usando el modo por defecto (kernel VSA, media resolucion con decodificador 2x) que rinde a 30,8 s por paso y 272 s por clip.
- Creacion de contenido para redes sociales: el modelo produce clips cortos con sonido sincronizado a partir de un prompt y referencias visuales, adecuado para piezas de 5 segundos con estilo controlado por imagenes de referencia.
- Previsualizacion de storyboards: dado un guion breve y una o varias imagenes de referencia, se generan tomas de prueba para validar encuadre, accion y atmosfera antes de una produccion mayor.
- Generacion con audio integrado: al incluir VAE de audio y referencias de audio, sirve para crear clips donde el sonido debe acompanar a la accion, como animaciones cortas o bumpers.
- Investigacion en eficiencia de inferencia: el repositorio documenta mediciones de memoria, throughput y modos alternativos (atencion densa, kernel VSA, reutilizacion de K/V), lo que lo convierte en una base para estudiar cuantizacion y streaming en MLX.
- Integracion en la aplicacion Shuttrr: los usuarios de la app pueden descargar el modelo desde el menu Models y usarlo con referencias ordenadas, sin configuracion manual, lo que facilita flujos de trabajo creativos en escritorio.
- Evaluacion de licencias y cumplimiento: util para equipos que necesiten analizar las implicaciones de la licencia MiniMax H3 antes de adoptar el modelo en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si aporta mediciones de inferencia en un Mac Studio M5 Max de 64 GB (prompt g04, semilla 7, 124 fotogramas, 352x640 con decodificador 2x):

| Configuracion | Tiempo por paso | Duracion del clip | Pico de memoria (MLX) |
|---|---|---|---|
| Atencion densa (conmutador de prueba) | 25,4 s | 228 s | 16,5 GB, swap estable |
| Kernel VSA (por defecto) | 30,8 s | 272 s | 16,5 GB, swap estable |
| Kernel VSA + reutilizacion de K/V de referencia (opt-in, aproximada) | 18,3 s | 185 s | 22,1 GB, swap estable |

A resolucion nativa 704x1280 sin decodificador 2x, la secuencia completa no cabe en un Mac de 64 GB: el watchdog de swap detiene la ejecucion antes del ultimo paso (aproximadamente 75 s por paso, 18,2 GB de pico, fallo en el paso 4).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pico en el modo por defecto; 22,1 GB con reutilizacion de K/V; la generacion en si necesita entre 6 y 22 GB segun el modo, gracias al streaming del transformer desde el SSD.
- GPU recomendadas: Apple Silicon de gama alta; el autor ha medido en un Mac Studio M5 Max de 64 GB. No hay datos para GPUs NVIDIA ni AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente (64 GB medidos); no hay mediciones en Macs mas pequenos, segun el autor.
- Opciones de despliegue: MLX y la aplicacion Shuttrr (0.4.3 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este pipeline de difusion.
- Latencia y throughput: 25,4 a 30,8 s por paso y 228 a 272 s por clip de 5,2 s en el modo por defecto; 18,3 s por paso y 185 s por clip con reutilizacion de K/V.
- Almacenamiento: repositorio de 65,1 GB (unos 61 GB de contenido funcional), con streaming desde SSD recomendado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Se puede senalar como referencia el modelo base FastVideo-FastH3-Omni-8-Step-V1, del que esta version es una conversion cuantizada: comparte arquitectura y licencia, pero esta version anade cuantizacion 4/8 bits, formato MLX y streaming para Apple Silicon. No se conocen alternativas de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Restriccion territorial severa: la licencia MiniMax H3 solo permite uso, modificacion y redistribucion fuera de la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. En Espana no se pueden descargar ni usar estos pesos.
- Licencia comunitaria con condiciones adicionales: conservar LICENSE y NOTICE, marcar archivos modificados, mostrar "MiniMax H3" en productos comerciales y solicitar autorizacion separada de MiniMax por encima de 20 millones de dolares de ingresos anuales.
- Los outputs no pueden usarse para mejorar otros modelos de IA; aplica la politica de uso aceptable (Exhibit A).
- Riesgo de alucinacion visual y de audio: la generacion condicionada por referencias puede producir inconsistencias de escena o desincronizacion, especialmente con la reutilizacion de K/V aproximada.
- Limitacion de resolucion y duracion: en un Mac de 64 GB, la resolucion nativa 704x1280 sin decodificador 2x no completa la secuencia; los clips medidos son de 124 fotogramas (5,2 s).
- Idiomas soportados no documentados; no hay informacion sobre sesgos.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- No hay mediciones en Macs con menos de 64 GB de memoria unificada.
- Es una conversion no oficial, no respaldada por MiniMax ni por FastVideo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SarthakRawool/FastH3-Omni-8-Step-V1-MLX-4bit-LowMem
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1
- Proyecto Shuttrr: https://github.com/sarthakrawool/shuttrr
