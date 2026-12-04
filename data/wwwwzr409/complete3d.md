# wwwwzr409/complete3d

## Resumen

Complete3D es un modelo de reconstruccion y completado de escenas 3D desarrollado por Zirui Wang, Weikai Huang, Jieyu Zhang, Xiang Li, James M. Rehg y Zhongzheng Ren (afiliaciones no detalladas en la informacion disponible). El modelo toma como entrada imagenes con pose conocida y una nube de puntos parcial, y produce una malla de escena completa y texturizada: reconstruye fielmente lo observado y completa de forma plausible las regiones no vistas.

El sistema se compone de tres modelos de flujo (flow models) independientes de aproximadamente 1.300 millones de parametros cada uno, organizados en tres etapas: estructura dispersa (sparse structure), geometria y apariencia. Cada etapa esta condicionada por las imagenes, la nube de puntos y, en el caso de la apariencia, los colores proyectados desde las imagenes. Los pesos se empaquetan en formato safetensors con el layout de TRELLIS.2.

La relevancia del modelo radica en unificar en un solo pipeline dos tareas habitualmente separadas, la reconstruccion de escenas y el completado de geometria, lo que resulta util para navegacion, simulacion y edicion de escenas a partir de capturas parciales. El repositorio ocupa 8,5 GB y se distribuye bajo licencia MIT, aunque depende en tiempo de ejecucion de decodificadores y de un codificador de imagen de terceros (TRELLIS.2-4B, TRELLIS-image-large y DINOv3 ViT-L/16) con sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos de flujo (flow matching) tipo DiT sobre representaciones latentes; pipeline de tres etapas (estructura dispersa, geometria, apariencia) |
| Parametros totales | Aproximadamente 3.900 millones (3 x 1.300 millones, uno por etapa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en bf16) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (pesos); dependencias con licencias propias |
| Formato de pesos | safetensors (con `pipeline.json` y un `<name>.json` de configuracion por modelo) |
| Entrada | Imagenes con pose y nube de puntos parcial (capturada o estimada) |
| Salida | Malla de escena completa y texturizada |
| Tamano del repositorio | 8,5 GB |

## Arquitectura y entrenamiento

Complete3D se estructura en tres etapas secuenciales de generacion mediante modelos de flujo. La primera etapa, `ss_flow_imgpts_dit_1_3B_64_bf16`, predice la estructura dispersa de la escena condicionada por imagenes, puntos y, opcionalmente, cajas de layout. La segunda, `slat_flow_imgpts2shape_dit_1_3B_512_bf16`, genera la geometria condicionada por imagenes, puntos y la estructura dispersa. La tercera, `slat_flow_imgshapecolor2tex_dit_1_3B_512_bf16`, produce la apariencia final condicionada por imagenes, geometria y colores proyectados desde las vistas de entrada. Cada etapa es un DiT de aproximadamente 1.300 millones de parametros que opera sobre representaciones latentes (SLAT, structured latents) a resolucion 512 en las etapas de geometria y apariencia, y 64 en la de estructura.

El modelo reutiliza los decodificadores y el codificador de imagen de TRELLIS.2-4B, TRELLIS-image-large y DINOv3 ViT-L/16, que no se duplican en el repositorio sino que se cargan en tiempo de ejecucion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (tecnicas propias de modelos de lenguaje, no aplicables directamente aqui). El modelo construye sobre GenRecon y TRELLIS.2 como trabajos previos.

## Capacidades

- Reconstruccion de escenas 3D a partir de imagenes con pose y una nube de puntos parcial.
- Completado plausible de geometria en regiones no observadas por las camaras.
- Generacion de malla texturizada con colores proyectados desde las imagenes de entrada.
- Condicionamiento opcional por cajas de layout para guiar la estructura de la escena.
- Estimacion de la nube de puntos a partir de las imagenes (soporte de `--scan_source vggt` en el driver de reconstruccion).
- Procesamiento por lotes de multiples escenas (`batch_reconstruct_scene.py`).
- Aplicaciones de completado de escaneos parciales y navegacion (segun el repositorio de codigo).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reconstruccion de interiores para realidad virtual: a partir de capturas con pose de una habitacion y una nube de puntos parcial, el modelo genera una malla completa y texturizada apta para motores de render en tiempo real.
- Navegacion robotica en entornos parcialmente explorados: el completado de geometria permite planificar rutas por zonas no observadas por el robot, usando la nube de puntos del sensor como condicion.
- Simulacion y entrenamiento de agentes: escenas completadas a partir de escaneos reales sirven como entornos sinteticos para aprendizaje por refuerzo o simulacion fisica.
- Edicion y postproduccion de escenas: el condicionamiento por cajas de layout permite reorganizar objetos y regenerar la geometria y textura coherentes con el nuevo layout.
- Digitalizacion de patrimonio y arquitectura: reconstruccion de edificios o salas a partir de fotografias con pose, completando oclusiones y zonas no fotografiadas.
- Pipeline de escaneo movil: integracion del driver por lotes sobre datasets como ScanNet++ para procesar colecciones de escenas de forma automatizada y generar mallas listas para visores web o motores 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con tres modelos de aproximadamente 1.300 millones de parametros en bf16 (unos 2,6 GB por etapa) mas los decodificadores y el codificador DINOv3 ViT-L/16, se requiere una GPU con memoria suficiente para cargar el pipeline completo; el calculo exacto no figura en la informacion.
- GPU recomendadas: no disponible. Por el tamano del pipeline, se espera que requiera GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM; no confirmado por el autor.
- GPU de consumo: no confirmado; la viabilidad en RTX 4090 u otras depende de la memoria total necesaria, no detallada.
- Opciones de despliegue: driver propio `batch_reconstruct_scene.py` del repositorio de codigo; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Complete3D | ~3.900 M (3 x 1.300 M) | Reconstruccion + completado de escenas 3D | Imagenes con pose + nube de puntos parcial | MIT (pesos) | Hugging Face |
| TRELLIS.2-4B | ~4.000 M | Generacion 3D a partir de imagen | Imagen | No disponible en la informacion | Hugging Face (Microsoft) |
| GenRecon | No disponible | Reconstruccion generativa de escenas | No disponible | No disponible | GitHub |

Complete3D se apoya en TRELLIS.2 y GenRecon como base tecnica, por lo que la comparacion directa de rendimiento no puede establecerse con los datos disponibles.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible, por lo que el rendimiento cuantitativo no puede verificarse.
- El modelo depende en tiempo de ejecucion de TRELLIS.2-4B, TRELLIS-image-large y DINOv3 ViT-L/16, cuyos terminos de uso deben aceptarse por separado y pueden imponer restricciones adicionales a las del MIT de los pesos.
- Los datasets de entrenamiento tienen sus propias licencias, no detalladas en la model card.
- El completado de regiones no observadas es plausible pero no verificado: puede generar geometria o textura inconsistentes con la realidad en zonas con poca cobertura de camaras.
- Requiere imagenes con pose conocida y una nube de puntos; la calidad de la reconstruccion depende de la precision de la estimacion de pose y de la nube de puntos de entrada.
- No dispone de capacidades de texto, razonamiento linguistico ni tool calling; no es adecuado para tareas de NLP.
- El repositorio es reciente (creado en diciembre de 2026) y no registra descargas ni valoraciones, por lo que su madurez en produccion no esta contrastada.
- El tamano del repositorio (8,5 GB) y la necesidad de descargar dependencias externas anaden complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/wwwwzr409/complete3d
- Paper (arXiv): https://arxiv.org/abs/2612.03578
- Project page: https://complete-3d.github.io/
- Codigo: https://github.com/Ziruiwang409/Complete3D
- TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- GenRecon: https://github.com/kasothaphie/GenRecon
- TRELLIS.2 (codigo): https://github.com/microsoft/TRELLIS.2
