# vamskrish/shamverse-aethercanvas-native

## Resumen
`vamskrish/shamverse-aethercanvas-native` es un repositorio de investigación de un autor individual (vamskrish) que recoge artefactos de un proyecto llamado AetherCanvas, un experimento de generación de imágenes desde cero (*from-scratch*) basado en *pixel diffusion transformers* (DiT). No es un modelo de lenguaje ni un asistente; su entrada es una instrucción de texto junto con ruido gaussiano RGB con semilla, y su salida es una imagen RGB propuesta. El repositorio incluye manuscrito técnico, paquete de reproducibilidad, cuadernos y registros de ejecución.

El tamaño del repositorio es de 0,0 GB y no se publican pesos entrenados: la *model card* indica explícitamente que no se liberan checkpoints nuevos ni endpoints. Los experimentos documentados son de escala muy reducida: un *fixture* procedural en CPU de 46.800 parámetros (12 pasos de optimización, tensor de salida 2×3×16×16), un DiT nativo de píxel de 900.048 parámetros entrenado 1.800 pasos sobre Fashion-MNIST a 32×32 en una Tesla T4, y un modelo v2 condicionado por clase a 28×28 en escala de grises con 905.793 parámetros (2.400 pasos). El autor califica el resultado como "failed practical quality gate", no apto para producción.

Su relevancia es documental y metodológica: sirve como referencia de reproducibilidad, de protocolo de derechos sobre datos y de evaluación honesta de fallos en generación de imágenes a pequeña escala, más que como modelo utilizable en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de píxel nativo (*pixel diffusion transformer*); 32×32 con parches de 4 píxeles, anchura 96 y cuatro bloques en el experimento Fashion-MNIST |
| Parametros totales | 46.800 (fixture CPU); 900.048 (DiT nativo Fashion-MNIST 32×32); 905.793 (v2 condicionado por clase, 28×28 en gris) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; la condición es una etiqueta de clase o una instrucción de texto breve |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no se publican pesos; el repositorio contiene código PyTorch (`aethercanvas.py`, `benchmark.py`), cuadernos y paquetes ZIP |

## Arquitectura y entrenamiento
La arquitectura es un *diffusion transformer* que opera directamente sobre píxeles (sin codificador latente tipo VAE). El experimento principal preparado usa píxeles de 32×32 con parches de 4 píxeles, dimensión interna de 96 y cuatro bloques, y está condicionado por clase sobre miniaturas de moda de Fashion-MNIST con licencia MIT revisada. El autor distingue explícitamente esta implementación de referencia de una arquitectura separada de 112M en HD para portátil, que no forma parte de la evidencia nativa publicada.

El entrenamiento se realizó con 1.800 actualizaciones de optimizador en una Tesla T4 en el experimento Fashion-MNIST (v385888625), midiendo error de velocidad en *held-out* separado por fuente, acuerdo de condicionamiento de clase y distancia de Fréchet sobre características del clasificador (no FID canónico). El modelo v2, separado, sumó 2.400 actualizaciones en T4 sobre 28×28 en escala de grises. No se documentan RLHF, DPO ni alineamiento por preferencias; la *model card* señala la guía (*guidance*), la compresión y el alineamiento por preferencias como capacidades prospectivas, no medidas.

## Capacidades
- Generación de imágenes de muy baja resolución (16×16, 28×28, 32×32) a partir de ruido gaussiano con semilla y, opcionalmente, una etiqueta de clase o una instrucción de texto breve.
- Diferencias de píxeles dependientes de la instrucción en el *fixture* procedural, lo que verifica el cableado (*wiring*) del modelo, no la calidad compositiva.
- Condicionamiento por clase en Fashion v2: un juez independiente coincidió con las etiquetas CFG2 en el 95,3 % de 1.000 imágenes generadas, frente al 10,4 % con condicionamiento nulo.
- Paridad numérica FP32/autocast verificada en 80 salidas emparejadas; FP32 contiguo fue el más rápido en todos los tamaños de lote probados, alcanzando 69,04 imágenes/s.
- No es un modelo de visión/OCR, ni un generador de vídeo, ni un agente de escritorio: la propia *model card* excluye esas funciones.
- No dispone de *tool calling*, *function calling*, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso
- Reproducción académica de un pipeline de difusión nativa en píxeles: el paquete `REPRODUCIBILITY.zip` y `run-reference.ipynb` permiten ejecutar el *fixture* en CPU y verificar la caída de pérdida de 2,3386567 a 1,0287393 en 12 pasos.
- Auditoría de protocolos de datos con derechos: el documento `AETHERCANVAS-FASHION-PROTOCOL.md` sirve como plantilla para registrar procedencia, licencias MIT y particiones disjuntas por fuente en conjuntos de imágenes.
- Validación de métricas de generación: el autor documenta distancia de Fréchet sobre características aprendidas en lugar de FID canónico (444,57 → 226,59), útil como ejemplo de medición honesta en informes de investigación.
- Docencia sobre evaluación crítica: el caso ilustra un *quality gate* fallido (acuerdo de clase 10,70 % → 14,30 % tras 1.800 pasos), mostrando que bajar la pérdida no implica generar imágenes útiles.
- Pruebas de integración de *harness* creativo: el repositorio describe un flujo que recibe imagen propuesta, instrucción, semilla, solver y revisión de configuración, y valida archivo y dimensiones antes de evaluar la composición.
- Estudio de eficiencia computacional en GPU consumible: los experimentos en Tesla T4 (900.048 parámetros, 69,04 imágenes/s en FP32 contiguo) sirven de línea base de rendimiento para modelos de difusión muy pequeños.

## Benchmarks y rendimiento

| Experimento | Métrica | Antes | Después |
|---|---|---|---|
| Fixture CPU procedural (46.800 params, 12 pasos) | Velocidad (loss) | 2,3386567 | 1,0287393 |
| DiT nativo Fashion-MNIST 32×32 (900.048 params, 1.800 pasos) | MSE de velocidad en held-out | 1,94051 | 0,21625 |
| DiT nativo Fashion-MNIST 32×32 | Acuerdo de etiqueta de clase | 10,70 % | 14,30 % |
| DiT nativo Fashion-MNIST 32×32 | Fréchet sobre características aprendidas (no FID canónico) | 444,57 | 226,59 |
| Fashion v2 28×28 gris (905.793 params, 2.400 pasos) | Acuerdo con juez independiente (CFG2) | — | 95,3 % frente a 10,4 % con condicionamiento nulo |

El autor concluye que las salidas 32×32 siguen siendo ruidosas y que se trata de un *failed practical quality gate*. No hay resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo. El modelo de 112M en HD es un lanzamiento separado no verificado por esta evidencia.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 0,9 M de parámetros en FP32 el peso es de unos pocos megabytes y cabe en cualquier GPU con memoria libre mínima.
- GPU utilizadas: Tesla T4 en Kaggle para los experimentos de 900.048 parámetros (1.800 pasos) y de 905.793 parámetros (2.400 pasos).
- Cabe en GPU consumible y en CPU: el *fixture* de 46.800 parámetros se ejecutó en CPU con inicialización aleatoria.
- Despliegue: no se ha demostrado ningún proveedor externo ni endpoint de producción; el repositorio se limita a código PyTorch, cuadernos de Colab/Jupyter y Kaggle.
- Rendimiento medido: 69,04 imágenes/s con FP32 contiguo en el test de precisión y disposición en GPU congelada; los resultados completos de latencia por lote no están detallados en la información disponible.
- Formato de pesos: no se publican pesos entrenados; solo se verifica internamente el hash de pesos finitos.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparaciones con otros modelos de difusión o DiT (Stable Diffusion, PixArt, DiT de Peebles et al., etc.), y la escala del experimento (menos de un millón de parámetros y resoluciones 16×16–32×32) no es directamente comparable con modelos de generación de imágenes publicados.

## Limitaciones y advertencias
- No se liberan pesos ni checkpoints entrenados; el repositorio contiene artefactos de reparación y evaluación, no un modelo serializado listo para inferencia.
- Las salidas 32×32 son ruidosas y el propio autor marca el resultado como *failed practical quality gate*; no hay generación de imágenes comercialmente valida.
- El resultado de Fashion v2 (95,3 % de acuerdo con CFG2) se obtuvo en una cohorte fija de test oficial y no establece rendimiento general de texto-a-imagen, HD ni en conjuntos externos.
- Los experimentos se ejecutaron sobre Fashion-MNIST, un conjunto de miniaturas en escala de grises; cualquier extrapolación a imágenes reales o a dominio abierto carece de evidencia.
- La resolución, el número de pasos y el tamaño de la muestra son reducidos, con incertidumbre no cuantificada de forma agrupada (*clustered uncertainty*) en esta ficha.
- Licencia no disponible: los términos de uso del repositorio no están declarados, lo que impide determinar permisos comerciales o de redistribución.
- La *model card* advierte explícitamente contra interpretar el repositorio como evidencia de un modelo de 112M, de pesos entrenados de "Still" o de un endpoint de producción.
- Datos de seguimiento (modelo v2) disponibles solo parcialmente; el cuaderno de reproducibilidad aparece deshabilitado (`AetherCanvas-FashionV2-DISABLED.ipynb`).

## Enlaces
- Hugging Face: https://huggingface.co/vamskrish/shamverse-aethercanvas-native
- Cuaderno Kaggle (ejecución exacta): https://www.kaggle.com/code/vams2krish/shamverse-aethercanvas-native-fashion-dit?scriptVersionId=385888625
- Cuaderno Kaggle (edición, no lanzado): https://www.kaggle.com/code/vams2krish/shamverse-aethercanvas-native-fashion-dit/edit
- Manuscrito técnico, paquetes de reproducibilidad, protocolo y resultados referenciados en la *model card* (rutas internas del repositorio: `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `REPRODUCIBILITY.zip`, `reference-run.json`, `AETHERCANVAS-FASHION-PROTOCOL.md`, `AETHERCANVAS-FASHION-RESULTS.md`, `AETHERCANVAS-FASHION-V2-RESULTS.md`, `report.json`, `generated-fashion-grid.png`, `aethercanvas.py`, `benchmark.py`, `AetherCanvas_Native_Fashion_Kaggle.ipynb`, `AetherCanvas-FashionV2-DISABLED.ipynb`).
- No se encontraron enlaces externos adicionales (artículos, blogs o demos) en la información disponible.
