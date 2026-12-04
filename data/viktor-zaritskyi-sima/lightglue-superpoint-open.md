# viktor-zaritskyi-sima/lightglue-superpoint-open

## Resumen

LightGlue for SuperPoint Open es un modelo de emparejamiento de puntos clave (keypoint matching) desarrollado por viktor-zaritskyi-sima. Se trata de un ajuste fino (fine-tune) del matcher LightGlue original de ETH Zurich, adaptado específicamente para funcionar con los descriptores de SuperPoint Open, la versión con licencia MIT del detector SuperPoint de Rémi Pautrat. El problema que resuelve es concreto: los pesos oficiales de LightGlue fueron entrenados con descriptores de Magic Leap SuperPoint y apenas producen emparejamientos correctos con SuperPoint Open, por lo que este fine-tune corrige esa incompatibilidad.

El modelo contiene únicamente el matcher, no los pesos de SuperPoint. Con 12.443.729 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero orientado a odometría visual e inercial en drones. Se ha entrenado sobre aproximadamente 39.000 pares de imágenes renderizadas en NVIDIA Isaac Sim desde una cámara de dron con inclinación de unos 15 grados, usando exclusivamente activos CC0 y CC-BY-4.0.

La relevancia actual reside en su entrenamiento con cuantización consciente (QAT) y su compilación a INT8 para el acelerador SiMa.ai Modalix, donde alcanza 24-25 ms por par de imágenes, suficiente para odometría a 30 fps. La licencia Apache-2.0 facilita su uso comercial e integración en pipelines de robótica y visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (transformer de emparejamiento de puntos clave sobre descriptores SuperPoint) |
| Parametros totales | 12.443.729 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); fijo a 512 puntos clave por imagen |
| Tipos de cuantizacion | Float (pesos tras QAT) e INT8 (compilado para SiMa.ai Modalix) |
| Idiomas soportados | no disponible (modelo de visión, no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; build INT8 empaquetado como `lightglue_superpoint_open_int8_mpk.tar.gz` |
| Libreria | lightglue |
| Pipeline | keypoint-matching |
| Modelo base | ETH-CVG/lightglue_superpoint |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es el matcher LightGlue, un transformer que recibe dos conjuntos de puntos clave con sus descriptores (256 dimensiones por punto, normalizados en L2) y produce una matriz de asignación logarítmica de scores de tamaño [1, 513, 513], donde la fila y columna finales corresponden al contenedor de no emparejados (dustbin). La entrada de puntos clave se normaliza centrándola en la imagen y dividiéndola por la mitad del lado mayor. El extractor SuperPoint Open se mantiene congelado y configurado a 512 puntos clave con radio NMS de 2.

El entrenamiento parte de los pesos oficiales de LightGlue para SuperPoint (Apache-2.0) y se realiza con el framework glue-factory. El conjunto de datos comprende unos 39.000 pares de entrenamiento y 4.500 de validación, renderizados en NVIDIA Isaac Sim desde una cámara frontal de dron (640x480, inclinada unos 15 grados hacia abajo) sobre una escena de aeródromo de 2x1 km. La verdad de referencia proviene de la profundidad y las poses renderizadas. La escena se construyó solo con activos CC0 y CC-BY-4.0 (edificios, vehículos, aeronaves y animales de Sketchfab; texturas y HDRIs de Poly Haven; terreno generado), verificando la licencia de cada archivo. Se aplicaron 4.000 pasos de entrenamiento con cuantización consciente (QAT) mediante sima-neat/qat, de modo que los pesos float conservan su precisión al compilarse a INT8.

## Capacidades

- Emparejamiento de puntos clave entre pares de imágenes mediante descriptores SuperPoint Open.
- Producción de la matriz de scores de asignación de LightGlue con contenedor de no emparejados.
- Integración en pipelines de odometría visual e inercial (VIO) para drones.
- Funcionamiento en precisión float y en INT8 compilado para SiMa.ai Modalix.
- Compatibilidad directa con la clase de `transformers` para LightGlue (el `config.json` es idéntico al de ETH-CVG/lightglue_superpoint).
- No incluye detección de puntos clave: requiere emparejarse con el extractor SuperPoint Open.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Odometría visual-inercial en drones: el modelo empareja puntos clave entre fotogramas consecutivos a 30 fps (24-25 ms por par en Modalix), permitiendo estimar el movimiento de la cámara con un error del 2,1-4,3 % de la distancia volada frente a GPS en pruebas reales.
- Navegación en entornos sin GPS: al operar con emparejamiento geométrico sobre imágenes, sirve para estimación de trayectoria en interiores o zonas con señal GPS degradada, donde la odometría visual es la fuente principal.
- Localización y mapeo visual (SLAM): el matcher aporta correspondencias entre fotogramas para construir mapas y cerrar bucles en sistemas de robótica aérea.
- Reconstrucción 3D y fotogrametría: los emparejamientos alimentan la estimación de pose relativa y la triangulación de puntos en pipelines de estructura a partir del movimiento.
- Despliegue en hardware de borde: la build INT8 para SiMa.ai Modalix permite ejecutar el matcher en un acelerador de bajo consumo integrado en el dron, sin depender de GPU externa.
- Integración en pipelines de visión con licencia permisiva: al ser Apache-2.0 y usar SuperPoint Open (MIT), encaja en productos comerciales de robótica y automoción sin restricciones de licencia del detector original.
- Evaluación y desarrollo con glue-factory: sirve como matcher de referencia para experimentos de investigación en emparejamiento de características sobre escenas renderizadas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en un dispositivo SiMa.ai Modalix con los pesos compilados a INT8.

| Metrica | Resultado |
|---|---|
| Recall en validación sintética (float, correcto si dentro de 3 px) | 0,978 |
| Recall en validación sintética (INT8) | 0,940 |
| Error VIO sitio 1 (5 segmentos, INT8) | 4,3 % de la distancia volada |
| Error VIO sitio 2 (3 segmentos, INT8) | 2,1 % de la distancia volada |
| Error VIO sitio 1, fine-tune anterior (INT8) | 5,1 % |
| Error VIO sitio 2, fine-tune anterior (INT8) | 2,1 % |
| Error de trayectoria en vuelos simulados (ciudad no vista, 4 vuelos de 55-220 m) | 0,24 % de la distancia volada |
| Error de trayectoria, fine-tune anterior en la misma prueba | 0,28 % |
| Latencia por par de imágenes en Modalix | 24-25 ms |

No se han publicado resultados de benchmarks estándar de visión (por ejemplo, MNN, HPatches) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 12,4 M de parámetros (unos 50 MB en float32, unos 12 MB en INT8), por lo que la memoria necesaria es mínima; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia en float; la build INT8 está compilada específicamente para SiMa.ai Modalix.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (por ejemplo, RTX 4090, RTX 3060) e incluso en CPU para uso no crítico en tiempo real.
- Opciones de despliegue: librería `lightglue`, framework glue-factory, clase de `transformers` para LightGlue y el SDK de SiMa.ai (2.1.3) para la build INT8.
- Latencia y throughput: 24-25 ms por par de imágenes en SiMa.ai Modalix, suficiente para 30 fps; no se dispone de cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| LightGlue SuperPoint Open (este modelo) | 12,4 M | 512 puntos clave, descriptores 256-d | Apache-2.0 | Fine-tune para SuperPoint Open; INT8 para SiMa.ai Modalix |
| ETH-CVG/lightglue_superpoint (base) | no disponible | 512 puntos clave | Apache-2.0 | Pesos oficiales entrenados con Magic Leap SuperPoint; escaso emparejamiento con SuperPoint Open |
| LightGlue original (cvg/LightGlue) | no disponible | puntos clave y descriptores variables | Apache-2.0 | Implementación de referencia del matcher de ETH Zurich |

No se dispone de datos de rendimiento comparables de otros matchers (por ejemplo, SuperGlue o LoFTR) en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están ajustados para una cámara de dron inclinada hacia abajo, resolución 640x480 y 512 puntos clave; no se han evaluado otras cámaras ni escenas.
- Los resultados INT8 provienen de una única compilación calibrada con 64 pares de imágenes; otra configuración del compilador o conjunto de calibración puede alterar la precisión.
- El repositorio contiene solo el matcher; es imprescindible emparejarlo con el extractor SuperPoint Open, que no se incluye.
- El contrato de entrada es el de LightGlue: posiciones de puntos clave normalizadas y descriptores de 256 dimensiones normalizados en L2.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento, y no admite tool calling.
- No se han publicado cifras de sesgo ni de alucinación (no aplican en el sentido habitual), pero el rendimiento fuera del dominio de entrenamiento (drones sobre escenas renderizadas) no está validado.
- La licencia Apache-2.0 permite uso comercial; los activos CC-BY-4.0 de la escena de entrenamiento están acreditados en CREDITS.md y no afectan a la licencia de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viktor-zaritskyi-sima/lightglue-superpoint-open
- Modelo base: https://huggingface.co/ETH-CVG/lightglue_superpoint
- Repositorio LightGlue: https://github.com/cvg/LightGlue
- Paper LightGlue: https://arxiv.org/abs/2306.13643
- SuperPoint Open (Rémi Pautrat): https://github.com/rpautrat/SuperPoint
- Framework glue-factory: https://github.com/cvg/glue-factory
- Herramienta QAT: https://github.com/sima-neat/qat
- Creditos de activos: https://huggingface.co/viktor-zaritskyi-sima/lightglue-superpoint-open/blob/main/CREDITS.md
