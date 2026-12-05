# nvidia/aerial-isac-neural-mti

## Resumen

NeuralMTI es un supresor de clutter aprendido para mapas range-Doppler (RD) de un receptor ISAC (Integrated Sensing and Communication) de NVIDIA Aerial. Lo desarrolla NVIDIA Corporation como parte del Aerial ISAC SDK, y su funcion es limpiar cada mapa despues de la supresion clasica de clutter por Descomposicion en Valores Singulares (SVD), eliminando el residuo que queda cerca de Doppler cero mientras conserva los blancos moviles. Se situa como etapa previa a un detector CFAR estandar, no como detector autonomo.

Tecnicamente es una red hibrida de 1,35 millones de parametros: una UNet convolucional con un cuello de botella de dos bloques Swin Transformer con atencion por ventanas. Recibe el mapa ya suprimido, el mapa crudo y estadisticos temporales alineados por shear de las CPIs anteriores (todos en dB sobre el suelo de ruido) y predice un residuo en dB que se suma al mapa suprimido. Su cabeza es solo atenuante (mediante softplus negativa), de modo que puede restar energia del mapa pero nunca anadirla.

Es relevante ahora porque es un ejemplo temprano de procesamiento de senal radar/ISAC con aprendizaje profundo integrado en una cadena de deteccion real (O-RAN, SRS de enlace ascendente), y porque su alcance de entrenamiento es deliberadamente estrecho y declarado como pre-release: solo simulacion con trazado de rayos, una escena, un tipo de blanco (esfera metalica) y un tipo de trayectoria. Esto lo convierte en una referencia metodologica mas que en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: UNet convolucional con cuello de botella Swin Transformer (2 bloques Swin, dim 160, ventana 8, 4 cabezas, ventanas desplazadas, sesgo de posicion relativa) |
| Parametros totales | 1.351.841 (1,35 M) con C = 7 canales de entrada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por CPI; el mapa de entrada es un tensor [B, C, D, R] y el cuello de botella opera sobre 32x32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la model card declara solo ingles; el modelo no es linguistico) |
| Licencia | OpenMDW-1.1 (Linux Foundation OpenMDW License Agreement, version 1.1) |
| Formato de pesos | no disponible (libreria pytorch; el tamano del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

La red es una UNet con dos downsamples por AvgPool y bloques de dos convoluciones con normalizacion por celda (CellNorm) y activacion GELU. El cuello de botella son dos bloques Swin Transformer con atencion por ventanas desplazadas, pensados para emparejar cada lobulo lateral con el lobulo principal que lo genero. El decodificador usa ConvTranspose con conexiones residuales (skips) y una cabeza 1x1 con salida atenuante mediante softplus negativa, sumada al canal 0 de la entrada. El mapa se submuestrea solo dos veces porque esta sobremuestreado y un blanco puntual ya ocupa varias celdas. CellNorm normaliza cada celda solo sobre sus canales, de forma que un recorte y el mapa completo producen la misma salida. La inspiracion de diseno declarada es DLSS Ray Reconstruction, y se entreno desde cero sin pesos preentrenados.

El entrenamiento se hizo exclusivamente sobre simulacion con Sionna Ray Tracer, con una referencia libre de clutter conocida de forma exacta. La model card no detalla el numero de tokens ni de muestras, la composicion del dataset ni si hubo RLHF o DPO (no aplica en este dominio). La entrada son mapas de magnitud range-Doppler en dB, con canales 0 a 5 en dB (mapa suprimido, mapa crudo y estadisticos temporales de CPIs previos alineados por shear) y un septimo canal. La evaluacion cuantitativa de la model card es solo sobre simulacion y sobre la misma cadena de procesamiento con la que se entreno.

## Capacidades

- Supresion de clutter en mapas range-Doppler derivados de estimaciones de canal SRS de enlace ascendente.
- Eliminacion del residuo cercano a Doppler cero que deja la supresion SVD clasica, conservando blancos moviles.
- Prediccion de un residuo en dB con cabeza estrictamente atenuante: nunca incrementa la energia del mapa.
- Procesamiento por CPI con estadisticos temporales alineados por shear de CPIs anteriores.
- Inferencia invariante a recorte gracias a la normalizacion por celda (CellNorm).
- Integracion como etapa previa a un detector CFAR dentro del Aerial ISAC SDK.
- Soporte de tool calling / function calling: no disponible (no es un modelo linguistico).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card declara solo ingles.
- Capacidades especiales: atencion por ventanas para relacionar lobulos laterales con lobulos principales; no dispone de vision, audio ni modo de razonamiento.

## Casos de uso

- Deteccion de UAV y peatones en redes 5G: el modelo limpia los mapas RD de SRS antes del CFAR, de modo que blancos lentos con desplazamiento Doppler pequeno dejan de confundirse con el residuo de clutter cerca de cero.
- Investigacion en ISAC: sirve como referencia reproducible para comparar supresion clasica (SVD con uno o dos componentes) frente a supresion aprendida sobre la misma cadena de procesamiento.
- Prototipado de cadenas de deteccion en O-RAN: al integrarse en el Aerial ISAC SDK, permite evaluar el impacto de una etapa aprendida dentro de un pipeline de deteccion ya existente.
- Generacion de datos y aumento de simulacion: al entrenarse con Sionna RT, el flujo del SDK permite generar escenas trazadas y estudiar la sensibilidad del supresor a distintos niveles de clutter.
- Estudio de arquitecturas hibridas CNN-Transformer en senal radar: su cuello de botella Swin de 32x32 es un caso concreto para medir si la atencion por ventanas aporta frente a una UNet puramente convolucional en mapas RD.
- Formacion y docencia: como ejemplo compacto (1,35 M de parametros) de diseno con cabeza atenuante y normalizacion por celda para tareas de regresion en dB.
- Validacion de preprocesado: util para comprobar si la alineacion por shear de los estadisticos temporales mejora la supresion en cadenas con CPIs solapadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparacion cualitativa sobre una CPI trazada de un blanco que se mueve a 3,6 m/s a 20 m: NeuralMTI toma como entrada el mapa SVD de un componente y se aproxima a la referencia libre de blanco, mientras que dos componentes SVD dejan todavia la cresta de clutter entre 5 y 10 m. No se aportan cifras agregadas de metrica (por ejemplo, relacion senal-clutter o probabilidad de deteccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 1,35 M de parametros el modelo es muy pequeno, pero la model card no publica cifras de memoria ni de latencia.
- GPU recomendadas: no disponible en la informacion proporcionada. El SDK de Aerial esta orientado a plataformas NVIDIA, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; por tamano de parametros seria previsible que quepa en GPU de consumo, pero no hay dato confirmado.
- Opciones de despliegue: integracion a traves del Aerial ISAC SDK (repositorio GitHub); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de supresion de clutter aprendida para mapas range-Doppler ISAC. La unica comparacion presente en la model card es frente a la supresion clasica por SVD (con uno y dos componentes), que no es un modelo de aprendizaje sino un metodo de procesamiento de senal.

## Limitaciones y advertencias

- Version pre-release (NeuralMTI v0.1.0) con alcance de entrenamiento estrecho: solo simulacion por trazado de rayos, una escena, un tipo de blanco (esfera metalica) y un tipo de trayectoria.
- No se ha probado sobre capturas reales; la evaluacion cuantitativa es exclusivamente sobre simulacion.
- La cadena de deteccion del SDK difiere de la cadena de entrenamiento en algunos puntos, segun advierte la propia model card.
- No es un detector autonomo: debe usarse como etapa previa a un detector CFAR.
- La cabeza es solo atenuante, por lo que no puede recuperar energia eliminada por una supresion SVD demasiado agresiva.
- Sesgos conocidos: no disponibles; el riesgo principal es el sesgo de simulacion (sim-to-real gap) derivado de entrenar con un unico escenario y un unico tipo de blanco.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de supresion excesiva de blancos reales o de residuos no eliminados fuera de la distribucion de entrenamiento.
- Limitaciones de idioma: la model card declara solo ingles; el modelo no procesa texto.
- Licencia OpenMDW-1.1: permite uso bajo los terminos de la Linux Foundation OpenMDW 1.1, pero la model card indica que el modelo es solo para investigacion y desarrollo; conviene revisar el archivo LICENSE para el uso comercial.
- El repositorio figura con 0.0 GB y 0 descargas, por lo que la disponibilidad de pesos y su empaquetado no estan confirmados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/aerial-isac-neural-mti
- Aerial ISAC SDK (GitHub): https://github.com/NVIDIA/aerial-isac-sdk
- NVIDIA Aerial: https://developer.nvidia.com/industries/telecommunications/ai-aerial
- Sionna RT (GitHub): https://github.com/NVlabs/sionna-rt
- Swin Transformer (ICCV 2021): https://openaccess.thecvf.com/content/ICCV2021/html/Liu_Swin_Transformer_Hierarchical_Vision_Transformer_Using_Shifted_Windows_ICCV_2021_paper.html
- U-Net (arXiv): https://arxiv.org/abs/1505.04597
- DLSS Ray Reconstruction (blog NVIDIA): https://blogs.nvidia.com/blog/ai-decoded-ray-reconstruction/
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
