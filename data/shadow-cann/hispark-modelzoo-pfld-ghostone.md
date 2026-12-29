# shadow-cann/hispark-modelzoo-pfld-ghostone

## Resumen

PFLD_GhostOne es un modelo de detección de puntos clave faciales (facial landmark detection) ultraligero, resultado de combinar la arquitectura PFLD con ideas de GhostNet y MobileOne, orientado a dispositivos embebidos y de borde. Lo publica el usuario shadow-cann en Hugging Face como espejo del catálogo HiSpark ModelZoo de HiSilicon, apuntando a aceleradores NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) sobre OpenHarmony y Linux.

El modelo tiene una entrada de 112 x 112 píxeles, 0,703 millones de parámetros y 0,156 GFLOPs, lo que lo sitúa en la categoría de redes de menos de un millón de parámetros aptas para inferencia en tiempo real en hardware de muy baja potencia. Su relevancia radica en que permite ejecutar detección de puntos clave faciales en NPU con cuantización A8W8 o A16W8 y formatos de modelo optimizados (.om), sin depender de GPU.

El repositorio se distribuye exclusivamente como modelo compilado para el runtime de HiSilicon, con licencia referenciada al proyecto upstream de GitHub, y la propia model card indica que el material es «solo para aprendizaje y evaluación».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PFLD con componentes de GhostNet y MobileOne (CNN ultraligera) |
| Parametros totales | 0,703 M (703 000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 112 x 112) |
| Tipos de cuantizacion | FP16, A16W8, A8W8 (en los ficheros .om distribuidos) |
| Idiomas soportados | zh (segun metadata del repo; no es un modelo de lenguaje) |
| Licencia | no disponible en el repo; referencia a la licencia del proyecto upstream (ver enlaces) |
| Formato de pesos | .om (modelo compilado para runtime de HiSilicon); no hay safetensors ni GGUF en el repositorio |
| Categoria | Vision por computador / deteccion de puntos clave faciales |
| Entrada | 112 x 112 |
| Computo | 0,156 GFLOPs |
| Framework de origen | PyTorch |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Hardware objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |

## Arquitectura y entrenamiento

PFLD_GhostOne parte del backbone PFLD (Practical Facial Landmark Detector) y lo modifica incorporando bloques de GhostNet (operaciones fantasma que generan mapas de caracteristicas adicionales de bajo coste) y principios de MobileOne (bloques reparametrizables para inferencia eficiente). El resultado es una red convolucional de 0,703 M de parametros y 0,156 GFLOPs que procesa una imagen de 112 x 112 píxeles.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion de las anotaciones, ni sobre el uso de tecnicas de refuerzo como RLHF o DPO (no aplicables a un detector de puntos clave). La model card no documenta innovaciones tecnicas adicionales mas alla de la mencionada combinacion de diseños, ni detalla la funcion de perdida ni el esquema de entrenamiento.

## Capacidades

- Deteccion de puntos clave faciales sobre imagenes de 112 x 112 píxeles.
- Inferencia en NPU HiSilicon con modelos compilados en formato .om (FP16, A16W8 y A8W8).
- Ejecucion en dispositivos con OpenHarmony y Linux.
- Diseño de bajo consumo apto para hardware de borde con recursos muy limitados (0,156 GFLOPs).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.
- No dispone de modo de vision generalista: la unica tarea documentada es la deteccion de puntos clave faciales.

## Casos de uso

- Desbloqueo seguro con reconocimiento facial: el modelo localiza los puntos clave de la cara en 112 x 112, base para alineacion y verificacion facial en dispositivos OpenHarmony con NPU integrada, donde el consumo y el coste computacional (0,156 GFLOPs) son criticos.
- Seguimiento de la atencion del conductor en cabina: la deteccion de puntos clave permite estimar la direccion de la mirada y la inclinacion de la cabeza en sistemas de alerta de fatiga, ejecutandose en Hi3516CV610 sin GPU.
- Expresiones y animacion de avatares en tiempo real: los puntos clave faciales alimentan avatares o filtros en aplicaciones de videollamada en dispositivos de borde, gracias a la baja latencia derivada del reducido coste de inferencia.
- Analisis de emociones en entornos comerciales: deteccion de la geometria facial para estimar expresiones en carteles interactivos o kioscos con NPU Hi3403V100.
- Control por gestos y mirada en interfaces de accesibilidad: el modelo proporciona la base de puntos clave para mapas de mirada y control sin raton en equipos con OpenHarmony.
- Preprocesamiento en pipelines de reconocimiento facial para edge computing: al ser tan ligero, puede ejecutarse como primera etapa de alineacion antes de un modelo de reconocimiento, en dispositivos con presupuesto de calculo minimo.
- Evaluacion y aprendizaje en simulacion: los modelos compilados (A8W8, A16W8, FP16) permiten comparar precision y velocidad en placas HiSilicon durante cursos o pruebas de desarrollo embebido, uso coherente con la advertencia de la model card de que el material es «solo para aprendizaje y evaluacion».

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo documentado: NPU HiSilicon Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610, en OpenHarmony o Linux.
- VRAM estimada: no aplica (ejecucion en NPU integrada, sin GPU dedicada). Con 0,703 M de parametros, la huella de pesos es inferior a 2 MB en FP16.
- GPU recomendadas: no disponibles; el repositorio no incluye scripts de inferencia en CUDA ni pesos en PyTorch.
- Cabe en consumer GPU: no procede; el formato .om esta compilado para el runtime de HiSilicon, no para CUDA.
- Opciones de despliegue: runtime de HiSilicon con ficheros .om; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables al formato).
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones de latencia ni FPS.
- Variantes de precision disponibles: FP16 (pfld_3403_nnn_fp16), A16W8 (pfld_3403_svp_nnn) y A8W8 (pfld_610_SVPNNN).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Computo | Contexto / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PFLD_GhostOne | 0,703 M | 112 x 112 | 0,156 GFLOPs | No aplica; .om compilado para NPU | Referencia a licencia upstream | Hugging Face (espejo HiSpark) y GitCode |
| PFLD (original) | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible en esta ficha |
| GhostNet-based landmark models | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible en esta ficha |
| MobileOne | no disponible | no disponible | no disponible | no disponible | no disponible | No disponible en esta ficha |

No hay datos comparativos disponibles en la informacion proporcionada para estimar diferencias de precision (error normalizado medio, NME) frente a PFLD original, GhostNet o MobileOne.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo es «solo para aprendizaje»; no se confirma autorizacion para uso comercial en produccion.
- La licencia no esta declarada en el repositorio de Hugging Face; solo se referencia la del proyecto upstream en GitHub, que debe consultarse antes de cualquier uso.
- Los ficheros distribuidos son modelos compilados (.om) para NPU HiSilicon; no hay pesos en safetensors ni en PyTorch, por lo que no se puede reentrenar ni cuantizar facilmente en otros entornos.
- La unica entrada documentada es de 112 x 112 píxeles; no se especifica como se tratan caras grandes, multiples rostros ni oclusiones.
- No hay datos sobre el dataset de entrenamiento, sesgos demograficos ni riesgo de alucinacion (el modelo no genera texto; el riesgo se traduce en detecciones erroneas de puntos clave en condiciones de iluminacion o pose adversas).
- El idioma declarado es zh y la documentacion esta en chino; la clasificacion de idiomas de la metadata no refleja capacidades de lenguaje, ya que es un modelo de vision.
- El numero de descargas y likes es 0 y el repositorio es un espejo con fecha de captura 2026-03-27, sin evidencia de mantenimiento continuo.
- No se publican benchmarks de precision ni de latencia, por lo que no se puede garantizar su rendimiento en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-pfld-ghostone
- Repositorio upstream (HiSpark ModelZoo, GitCode): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/detection/PFLD_GhostOne
- Referencia de licencia del proyecto PFLD_GhostOne: https://github.com/AnthonyF333/PFLD_GhostOne/blob/main/LICENSE
- Repositorio PFLD_GhostOne (GitHub): https://github.com/AnthonyF333/PFLD_GhostOne
- Ficha del portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lqi4scf92000
- Paper PFLD (referencia general, no enlazado en la model card): no disponible en la informacion proporcionada.
