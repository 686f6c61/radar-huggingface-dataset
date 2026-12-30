# venkatnani2750/LTX-2.5-video-only-GGUF

## Resumen

LTX-2.5 video-only (GGUF) es una variante podada del modelo de generacion de video LTX-2.5 de Lightricks, publicada por el usuario venkatnani2750 sobre el checkpoint cuantizado en GGUF de Unsloth. El modelo conserva integramente las 1.491 matrices de pesos responsables de la sintesis de video (incluidos los 48 bloques del transformer) y elimina las 2.858 matrices dedicadas exclusivamente al audio, reduciendo el fichero de 12,0 GB a 8,7 GB sin reentrenar nada.

El resultado es un modelo text-to-video que genera clips mudos y que, segun las mediciones del autor en una unica NVIDIA T4 de 15,6 GB a 768x448 y 97 fotogramas, baja el pico de memoria de 12,55 GB a 9,38 GB y el tiempo por clip de 9,3 a 8,1 minutos. Su relevancia es practica: permite ejecutar una generacion de video de ~22B con cuantizacion UD-Q3_K_XL en GPUs modestas y de generacion anterior, a costa de perder toda capacidad de audio.

El proyecto esta marcado explicitamente como material de educacion e investigacion, no comercial, y no es una publicacion oficial ni de Lightricks ni de Unsloth. El autor publica el codigo, los notebooks de inferencia y los experimentos en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de video (LTX-2.5), 48 bloques; variante sin rama de audio |
| Parametros totales | 14.735.883.648 segun metadatos del Hub (el autor describe el checkpoint base como un modelo de 22B; no disponible la cifra exacta tras el podado) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q3_K_XL (variante destilada de 8 pasos) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (licencia "other" con restricciones; ver limitaciones) |
| Formato de pesos | GGUF (fichero `ltx-2.5-video-only-UD-Q3_K_XL.gguf`, SHA-256 `50c581ce3657ce94baa036e4ba585a2784f1acdb058ba925df207c623d7cdbc2`) |

## Arquitectura y entrenamiento

El modelo parte de `distilled/ltx-2.5-22b-distilled-UD-Q3_K_XL.gguf` del repositorio `unsloth/LTX-2.5-GGUF`, que es a su vez una version cuantizada y destilada (configurada para 8 pasos de inferencia) de `Lightricks/LTX-2.5`. La variante publicada aplica unicamente modificación estructural de los pesos: se eliminan 2.858 de las 4.349 matrices, todas ellas dedicadas en exclusiva al audio, y se conservan sin cambios byte a byte las 1.491 restantes, que incluyen los 48 bloques del modelo. No se ha realizado ningun tipo de entrenamiento, ajuste fino, RLHF ni DPO.

El autor reporta que, con el audio desactivado, el modelo original produce exactamente la misma salida que esta variante en el clip probado, lo que sugiere que la rama de video opera de forma practicamente independiente de la de audio. Como complemento, el modelo puede usarse junto al LoRA de control `Lightricks/LTX-2.3-22b-IC-LoRA-Union-Control` para seguir una escena de Blender por profundidad, con un pico de memoria de 9,74 GB. Para generar video se necesitan ademas el codificador de texto y el decodificador de video de LTX-2.5, descargados por separado de sus paginas originales.

## Capacidades

- Generacion de video a partir de texto (pipeline `text-to-video`) en resoluciones como 768x448 y secuencias de 97 fotogramas.
- Inferencia destilada en pocos pasos (8 pasos en el checkpoint base).
- Generacion exclusivamente visual: no sintetiza audio ni procesa voz.
- Control condicional de escena mediante el LoRA Union-Control de LTX-2.3 (mapa de profundidad, entre otros), apto para renderizado guiado desde Blender.
- Ejecucion en cuantizacion GGUF de 3 bits (UD-Q3_K_XL) optimizada para GPUs con poca VRAM.
- Soporte de tool calling, agentes, vision, matematicas y razonamiento: no disponible (el modelo es generativo de video, no un LLM conversacional).
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de video generativo en investigacion: el modelo permite experimentar con LTX-2.5 en una unica T4 de 15,6 GB (pico de 9,38 GB), lo que facilita reproducir experimentos academicos sin acceso a GPUs de centro de datos.
- Generacion de planos B-roll mudos para montaje: al producir clips sin pista de audio, se integran directamente en lineas de edicion donde la musica o la locucion se anaden en postproduccion.
- Renderizado guiado desde escenas 3D: combinado con el LoRA Union-Control de profundidad, puede convertir una escena de Blender en video con coherencia geometrica, util para previsualizacion de animatic y storyboards.
- Aumento de datos sinteticos para vision por computador: generacion de clips de entrenamiento etiquetados en entornos controlados, donde no se requiere sonido.
- Investigacion sobre compresion de modelos: el repositorio y los notebooks documentan el proceso de podado de pesos, sirviendo como caso de estudio reproducible de reduccion de tamano en modelos multimodales.
- Demostraciones educativas de difusion en video: la reduccion de huella de memoria permite desplegar el modelo en aulas o laboratorios con hardware de gama media.
- Previsualizacion rapida en estudios pequenos: con 8,1 minutos por clip en T4, es viable iterar sobre variantes de un plano antes de un render final de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, VBench, FVD u otros) en la informacion disponible. El autor unicamente aporta mediciones propias de recursos en una NVIDIA T4 (15,6 GB) con resolucion 768x448 y 97 fotogramas:

| Metrica | Con audio (original) | Este modelo |
|---|---|---|
| Tamano del fichero | 12,0 GB | 8,7 GB |
| Pico de memoria GPU | 12,55 GB | 9,38 GB |
| Tiempo por clip | 9,3 min | 8,1 min |
| Pico de memoria con LoRA de profundidad | no disponible | 9,74 GB |

El autor advierte que se trata de pruebas iniciales con una sola semilla y evaluacion mayoritariamente visual sobre tres clips. No se reporta perdida visible de calidad en esa comparacion.

## Requisitos de hardware

- VRAM estimada: 9,38 GB de pico en la configuracion de referencia (768x448, 97 fotogramas, Q3_K_XL), y 9,74 GB si se anade el LoRA de control por profundidad.
- GPU medidas: NVIDIA T4 de 15,6 GB, con 8,1 minutos por clip.
- No cabe en GPU de 8 GB tal cual, segun el propio autor.
- GPU recomendadas: no disponible mas alla de la T4 reportada; por la huella medida encaja en tarjetas de 12 GB o superiores de gama consumer (p. ej. RTX 3060 12 GB o superiores) siempre que el conjunto de codificador de texto y decodificador se ajuste, extremo no verificado en la informacion disponible.
- Opciones de despliegue: carga via `huggingface_hub` con los notebooks del repositorio de GitHub del autor. El autor indica que otros programas como ComfyUI no han sido probados. No se reporta soporte verificado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 8,1 minutos por clip de 97 fotogramas en T4 con 8 pasos de difusion; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| LTX-2.5 video-only GGUF (este) | 14,7B en metadatos del Hub | GGUF UD-Q3_K_XL | LTX-2.x Community License | 8,7 GB; solo video; 9,38 GB pico en T4 |
| LTX-2.5 original (`Lightricks/LTX-2.5`) | 22B segun nomenclatura del checkpoint destilado | pesos originales / GGUF | LTX-2.x Community License | Incluye audio; 12,0 GB en la variante GGUF destilada |
| `unsloth/LTX-2.5-GGUF` | 22B segun nomenclatura | GGUF | LTX-2.x Community License | Repositorio base del que proviene este podado; incluye audio |
| Otros modelos text-to-video abiertos | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- No genera ni comprende audio: no hay sincronia labial, por lo que en planos con dialogo hace falta un paso independiente de lip-sync.
- Las caras de personas en movimiento rapido pueden emborronarse, limitacion heredada del modelo original.
- No cabe en GPUs de 8 GB tal cual.
- La licencia LTX-2.x Community License Agreement impone restricciones de uso (seccion 4 y apendice A): las empresas con 10 millones de dolares o mas de ingresos anuales necesitan una licencia de pago adicional de Lightricks para usos no permitidos como no comerciales.
- El propio autor la marca para educacion e investigacion, no para uso comercial.
- Obligacion de declarar que los videos son generados por IA y de no suplantar a personas reales sin consentimiento.
- No es una publicacion oficial de Lightricks ni de Unsloth, y ninguna de las dos companias esta vinculada al proyecto.
- Validacion limitada: tres clips, una semilla y evaluacion visual, sin benchmarks objetivos.
- Punto de partida cuantizado en 3 bits y destilado, lo que puede introducir artefactos que no aparecerian en los pesos originales en precision alta.
- Compatibilidad no verificada con ComfyUI u otros runners; requiere ademas codificador de texto y decodificador de video descargados por separado.
- Riesgo de alucinacion visual en escenas complejas y sesgos de los datos de entrenamiento del modelo base: no disponible su analisis detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/venkatnani2750/LTX-2.5-video-only-GGUF
- Repositorio base cuantizado: https://huggingface.co/unsloth/LTX-2.5-GGUF
- Modelo original: https://huggingface.co/Lightricks/LTX-2.5
- LoRA de control de profundidad: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Union-Control
- Codigo y notebooks: https://github.com/venkatbayanaboina/blender-depth-to-video
- Notebooks: https://github.com/venkatbayanaboina/blender-depth-to-video/tree/main/notebooks
- Licencia completa: LICENSE en el repositorio del modelo
