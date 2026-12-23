# VCLab-PolyU/Robust3R

## Resumen

Robust3R es un modelo de reconstruccion 3D feed-forward disenado para recuperar geometria coherente y poses de camara a partir de videos de baja calidad (LQ) degradados, manteniendo una precision comparable a los modelos existentes cuando la entrada es de alta calidad (HQ). Lo desarrollan investigadores de The Hong Kong Polytechnic University (PolyU) y del Eastern Institute of Technology de Ningbo, con Kai Guan como primer autor y Wentao Zhu y Lei Zhang como autores de correspondencia.

El modelo aborda un problema concreto: los sistemas de reconstruccion 3D actuales se degradan notablemente cuando el video de entrada presenta ruido, desenfoque, compresion o baja resolucion, lo que provoca deriva de camara y geometria incoherente. Robust3R se entrena en tres etapas (destilacion de camara entre calidades, destilacion de profundidad guiada por restauracion y restauracion de apariencia guiada por geometria) y en inferencia predice en una sola pasada poses de camara, mapas densos de puntos 3D y fotogramas RGB restaurados.

El repositorio de Hugging Face ocupa 0,2 GB, se distribuye como pesos PyTorch y esta etiquetado en el pipeline de estimacion de profundidad, aunque sus capacidades abarcan reconstruccion 3D, estimacion de pose y restauracion de video. Es relevante para pipelines de vision por computador que trabajan con material capturado en condiciones reales y no controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo feed-forward de reconstruccion 3D; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la demo procesa por defecto los primeros nueve fotogramas consecutivos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; la model card no lista idiomas) |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repositorio de 0,2 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, numero de capas, dimensiones) ni el volumen o composicion del conjunto de entrenamiento. Si describe el esquema de entrenamiento en tres etapas:

- **Cross-Quality Camera Distillation (CQCD)**: transfiere representaciones de camara y movimiento relativo desde un profesor congelado que ve fotogramas limpios hacia el modelo que ve sus versiones degradadas.
- **Restoration-Guided Depth Distillation (RGDD)**: combina caracteristicas de restauracion de video a multiples niveles con supervision de profundidad procedente del profesor limpio para recuperar geometria mas fina.
- **Geometry-Guided Appearance Restoration (GGAR)**: emplea la geometria reconstruida y su confianza para refinar el latente de restauracion de video, generando fotogramas RGB restaurados que colorean la nube de puntos.

En inferencia, el modelo realiza una unica pasada hacia adelante que produce poses de camara, mapas densos de puntos 3D y fotogramas RGB restaurados. La demo incluida utiliza videos emparejados de ScanNet y requiere una GPU con soporte CUDA. No se especifican datos sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconstruccion 3D feed-forward a partir de video, en una sola pasada de inferencia.
- Estimacion de poses de camara robusta frente a degradaciones de calidad (ruido, baja resolucion, compresion).
- Estimacion de profundidad densa y generacion de mapas de puntos 3D.
- Restauracion de video: produce fotogramas RGB restaurados que se usan para colorear la nube de puntos.
- Recuperacion de geometria coherente en videos LQ con reduccion de la deriva de camara.
- Mantenimiento de precision comparable en videos HQ limpios.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues; es un modelo exclusivamente de vision 3D.

## Casos de uso

- **Reconstruccion 3D de grabaciones moviles de baja calidad**: el modelo procesa videos capturados con moviles o camaras de bajo coste y recupera poses y geometria coherente pese al ruido y la compresion, algo que los modelos feed-forward estandar no manejan bien.
- **Digitalizacion de interiores con ScanNet y datasets similares**: la demo oficial emplea videos emparejados de ScanNet, lo que lo hace adecuado para pipelines de reconstruccion de escenas interiores con material degradado.
- **Restauracion de video acoplada a reconstruccion**: al generar fotogramas RGB restaurados en la misma pasada, sirve para producir nubes de puntos coloreadas de mayor fidelidad sin un pipeline de restauracion separado.
- **Pipelines de fotogrametria en condiciones reales**: en drones, inspeccion industrial o robotica donde la captura no es controlada, el modelo reduce la deriva de camara que degrada la reconstruccion.
- **Preprocesado para modelos 3D posteriores**: las poses de camara y los mapas de puntos estimados pueden alimentar etapas de segmentacion, deteccion 3D o generacion de mallas.
- **Investigacion en vision 3D robusta**: el codigo, los pesos y los videos de ejemplo permiten reproducir los experimentos de destilacion entre calidades y evaluar la robustez frente a degradaciones.
- **Prototipado con demo interactiva**: el proyecto publica una demo interactiva y un script `demo.py` para probar la reconstruccion sobre videos LQ de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que Robust3R reduce la deriva de camara y recupera geometria coherente en videos LQ manteniendo una precision comparable en videos HQ, sin cifras concretas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repositorio de pesos ocupa 0,2 GB, pero no se indica el consumo de memoria en ejecucion.
- **GPU recomendadas**: no disponible. La model card solo exige una GPU con soporte CUDA; el entorno de referencia usa PyTorch 2.8.0 con CUDA 12.6.
- **Compatibilidad con GPU de consumo**: no confirmada en la documentacion; al no publicarse el consumo de VRAM no puede asegurarse que quepa en tarjetas consumer.
- **Opciones de despliegue**: inferencia directa con PyTorch mediante el script `demo.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- **Latencia y throughput**: no disponibles. La demo procesa por defecto los primeros nueve fotogramas consecutivos del video.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de Robust3R que permitan una comparativa cuantitativa fiable con alternativas de reconstruccion 3D feed-forward. La informacion disponible no identifica modelos comparables ni cifras de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust3R | no disponible | no disponible | no disponible | no disponible | Hugging Face (VCLab-PolyU/Robust3R), GitHub y pagina de proyecto |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no especificada**: la model card y la ficha de Hugging Face no indican licencia, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- **Documentacion tecnica incompleta**: no se publican numero de parametros, arquitectura interna, datos de entrenamiento ni consumo de VRAM, lo que dificulta planificar su despliegue en produccion.
- **Riesgo de alucinacion geometrica**: como todo modelo feed-forward de reconstruccion, puede generar geometria plausible pero incorrecta en regiones con poca textura o degradacion severa; no se documentan metricas de error.
- **Dependencia de CUDA**: la inferencia requiere GPU NVIDIA con CUDA; no se menciona soporte para CPU ni para aceleradores alternativos.
- **Ambito limitado a vision**: no es un modelo de lenguaje; no ofrece generacion de texto, tool calling ni capacidades multilingues.
- **Entrada de video acotada en la demo**: el ejemplo procesa nueve fotogramas consecutivos por defecto; no se documenta el comportamiento con secuencias mas largas ni el limite maximo de fotogramas.
- **Madurez temprana**: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la model card advierte de que el acceso puede requerir autenticacion si el repositorio es privado.

## Enlaces

- Hugging Face: https://huggingface.co/VCLab-PolyU/Robust3R
- Pagina de proyecto: https://polyu-vclab.github.io/Robust3R/
- Demo interactiva: https://polyu-vclab.github.io/Robust3R/#demo
- Repositorio GitHub: https://github.com/PolyU-VCLab/Robust3R
- Paper (arXiv): https://arxiv.org/abs/2612.37177
