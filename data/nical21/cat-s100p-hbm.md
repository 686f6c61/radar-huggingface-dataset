# Nical21/cat-s100p-hbm

## Resumen

CAT S100P HBM es un paquete de inferencia para robótica que implementa el modelo CAT (capability-aware traversability) compilado a formato HBM de int16 para el acelerador D-Robotics S100P (arquitectura nash-m, OpenExplorer 3.7.0). Lo publica el usuario Nical21 en Hugging Face, a partir del proyecto upstream `mirrormetech/cat_s100p`, y resuelve el problema de estimar la transitabilidad del terreno a partir de imagen RGB pura, sin necesidad de cámara de profundidad.

El pipeline combina un backbone DINOv3 ViT-B/16, un módulo CLIPSeg y un decodificador SPADE de CAT. La variante por defecto (`zero16`) está calibrada con características de profundidad a cero, de modo que la rama de profundidad se omite en tiempo de ejecución; se incluye además una variante RGB-D como respaldo opcional. El repositorio ocupa 0,4 GB e incluye los binarios HBM, el checkpoint de CAT, prototipos, vectores, embeddings de prompt y sumas de comprobación SHA-256.

Su relevancia actual radica en que permite desplegar un modelo de transitabilidad sobre hardware embebido de bajo consumo (112,6 MB de RSS pico y 71,7 ms de latencia en configuración de cuatro robots) usando solo una cámara RGB convencional, lo que simplifica el hardware de percepción en plataformas rodantes, cuadrúpedos y ATV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 (backbone) + CLIPSeg + decodificador SPADE de CAT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | int16 (HBM compilado para nash-m); se menciona una referencia FP32 para RGB-D en la evaluación |
| Idiomas soportados | no disponible |
| Licencia | dinov3-license (bundle con componentes MIT, Apache-2.0 y DINOv3 License; no es MIT-only) |
| Formato de pesos | HBM (nash-m, OE 3.7.0), más checkpoint CAT y artefactos auxiliares |

## Arquitectura y entrenamiento

El modelo es un sistema de percepción visual para robótica, no un modelo de lenguaje. El backbone es DINOv3 ViT-B/16, sobre el que se añade CLIPSeg para segmentación guiada por prompt y un decodificador SPADE propio de CAT que produce la máscara o mapa de transitabilidad. La variante `zero16` se calibró con características de profundidad a cero, lo que permite saltar la rama de profundidad y operar con RGB puro; existe una especialización RGB-only de 317128 entradas para el cuadrúpedo y una variante RGB-D de respaldo.

El entrenamiento se apoya en el proyecto upstream `EESC-LabRoM/capability-aware-traversability` (licencia MIT) y en pesos CLIPSeg `CIDAS/clipseg-rd64-refined` (Apache-2.0). La evaluación se realizó con etiquetas de máscara positiva de WayFAST sobre 12 fotogramas y cuatro robots, y con el proxy NaviTrace frente a una referencia RGB-D en FP32. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO, que en este tipo de modelo no aplican.

## Capacidades

- Estimación de transitabilidad del terreno a partir de imagen RGB pura, sin cámara de profundidad.
- Segmentación guiada por prompt mediante CLIPSeg y decodificador SPADE.
- Funcionamiento en cuatro configuraciones de robot: rodante (wheeled), cuadrúpedo (quadruped) y ATV, entre las variantes incluidas.
- Variante RGB-D opcional cuando hay cámara de profundidad disponible.
- Ejecución en hardware embebido D-Robotics S100P con binarios HBM precompilados.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo; el pipeline es de robótica (`pipeline: robotics`).

## Casos de uso

- Navegación autónoma de robots rodantes: el modelo genera un mapa de transitabilidad por fotograma que un planificador local usa para evitar terreno no transitable; la variante `zero16` evita instalar cámara de profundidad y reduce coste y peso.
- Cuadrúpedos de inspección: la especialización RGB-only de 317128 entradas está pensada para este robot y alcanza un recall de 0,9805 en la evaluación WayFAST, adecuada para patrullas en interiores o exteriores con iluminación variable.
- Vehículos ATV o plataformas agrícolas: la variante ATV obtiene recall 0,9670 e IoU 0,9397, útil para asistencia a la conducción en campo o detección de obstáculos en caminos no estructurados.
- Despliegue en borde con recursos limitados: con 112,6 MB de RSS pico y 71,7 ms por inferencia en cuatro robots, cabe en placas S100P con presupuesto de memoria reducido.
- Integración en pipelines de percepción existentes: los binarios HBM se cargan con `hobot-dnn` en RDK OS 4.1.0, por lo que se puede sustituir un módulo de transitabilidad previo sin cambiar el resto del stack.
- Validación y recalibración en dominio propio: el repositorio incluye checkpoint CAT, prototipos y vectores para recalibrar el modelo con datos del robot objetivo antes de producción.

## Benchmarks y rendimiento

Evaluación con etiquetas de máscara positiva de WayFAST, 12 fotogramas, cuatro robots en placa INT16:

| Robot | Path recall | Precision | IoU | AUC |
|---|---:|---:|---:|---:|
| Wheeled | 0,9486 | 0,9958 | 0,9446 | 0,9993 |
| Quadruped | 0,9805 | 0,9289 | 0,9097 | 0,9967 |
| ATV | 0,9670 | 0,9724 | 0,9397 | 0,9981 |

Comparación con RGB-D INT16: wheeled 0,707 de recall y quadruped 0,833; el RGB puro mejora el recall y reduce ligeramente la precisión. Latencia en configuración de cuatro robots: 71,7 ms con 112,6 MB de RSS pico.

Proxy NaviTrace frente a RGB-D FP32: MAE de 0,0801 en cuatro robots con calibración `zero16`, frente a 0,0678 de la referencia RGB-D INT16.

## Requisitos de hardware

- Acelerador objetivo: D-Robotics S100P (nash-m), con OpenExplorer 3.7.0 y `hobot-dnn` 4.1.0 en RDK OS 4.1.0.
- Memoria: 112,6 MB de RSS pico en la configuración de cuatro robots.
- Latencia: 71,7 ms por inferencia en placa INT16 con cuatro robots.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con A100/H100; los binarios HBM están atados a nash-m y OE 3.7.0.
- Despliegue: carga directa de los ficheros `.hbm` mediante el runtime incluido en `runtime/`; otras toolchains requieren recompilación.
- Los mapas verificados en RDK OS 4.1.0 son bit-idénticos a los de 4.0.3.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAT S100P HBM (este) | Transitabilidad CAT + DINOv3 + CLIPSeg, int16 HBM | RGB puro (RGB-D opcional) | DINOv3 License + MIT + Apache-2.0 | Hugging Face, posible gating |
| CAT RGB-D INT16 (referencia del mismo repo) | Misma arquitectura con rama de profundidad | RGB-D | Ídem | Incluido en el bundle |
| WayFAST | Etiquetado de máscara positiva usado como referencia de evaluación | RGB / RGB-D | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La puntuación de transitabilidad es una estimación del modelo y no una garantía de seguridad; debe validarse en el robot concreto antes de usarla en producción.
- El RGB puro se validó en NaviTrace, GrandTour y WayFAST; es necesario revalidar en el dominio de despliegue.
- La licencia DINOv3 impone restricciones de uso (militar, nuclear, espionaje, armas ilegales) y exige revisar la licencia antes de redistribuir artefactos derivados.
- El bundle no es solo MIT: incluye componentes con licencias MIT, Apache-2.0 y DINOv3; véase `THIRD_PARTY_NOTICES.md`.
- Los binarios HBM están ligados a nash-m y OE 3.7.0; otras toolchains requieren recompilación.
- El repositorio puede estar con gating; el acceso implica aceptar la DINOv3 License y los términos de datos.
- No hay información sobre sesgos, idiomas ni riesgo de alucinación, dado que no es un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Nical21/cat-s100p-hbm
- Repositorio upstream: https://github.com/mirrormetech/cat_s100p
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Documentación RGB-only: https://github.com/mirrormetech/cat_s100p/blob/main/docs/18_RGB_ONLY_zh.md
- Documentación de recalibración: https://github.com/mirrormetech/cat_s100p/blob/main/docs/19_RECALIBRATION_zh.md
- Documentación de etiquetas WayFAST: https://github.com/mirrormetech/cat_s100p/blob/main/docs/20_WAYFAST_LABEL_zh.md
