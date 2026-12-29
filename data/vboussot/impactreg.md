# VBoussot/ImpactReg

## Resumen

IMPACT-Reg es un conjunto de presets de registro deformable multimodal de imagenes medicas (MR, CT y CBCT) construido sobre KonfAI, una libreria de aplicaciones de imagenes medicas desarrollada por VBoussot. El modelo resuelve el problema de alinear dos exploraciones del mismo paciente, incluso cuando pertenecen a modalidades distintas, algo habitual en radiocirugia, radioterapia guiada por imagen y fusion diagnostica-terapeutica.

La pieza central es la metrica de similitud semantica IMPACT, que usa caracteristicas profundas extraidas de modelos de segmentacion y de fundacion preentrenados (MIND, TotalSegmentator y anatomix) en lugar de metricas clasicas de intensidad. De esta forma, el registro entre modalidades funciona sobre estructuras anatomicas y no sobre niveles de gris, manteniendo deformaciones suaves y fisicamente plausibles.

La relevancia actual radica en que agrupa en una sola interfaz tres motores de registro consolidados (Elastix, ConvexAdam mediante itk-impact y FireANTs), permite combinar presets en forma de ensamblado y expone el resultado como un campo de desplazamiento ITK estandar (`Transform.h5`), integrable tanto en scripts como en la extension SlicerImpactReg de 3D Slicer. El repositorio, publicado el 20 de noviembre de 2025 y actualizado a finales de 2026, acumula mas de 14.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Registro no supervisado basado en optimizacion (metricas de similitud y campo de deformacion), con caracteristicas profundas de modelos preentrenados de segmentacion/fundacion (MIND, TotalSegmentator, anatomix) |
| Parametros totales | No disponible (no existe un unico modelo neuronal; el peso reside en los motores de optimizacion y los modelos de caracteristicas de terceros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada: par de volumenes 3D, fija y movil, con mascaras opcionales) |
| Tipos de cuantizacion | No disponible (metricas de similitud y campos de desplazamiento, no pesos cuantizables) |
| Idiomas soportados | No disponible (modelo de imagen medica, no textual) |
| Licencia | Apache 2.0 (los presets FireANTs invocan FireANTs bajo su propia licencia, FireANTs License v1.0) |
| Formato de pesos | No aplica / no disponible; salida en `Transform.h5` (campo de desplazamiento ITK en milimetros sobre la rejilla fija). Modelos de caracteristicas obtenidos de `VBoussot/impact-torchscript-models` |

Presets disponibles:

| Preset | Par | Motor | Descripcion |
|---|---|---|---|
| `Elastix#rigid` | cualquiera | elastix | Alineamiento rigido con informacion mutua multi-resolucion |
| `Elastix#rigid_bspline` | cualquiera | elastix | Rigido y refinamiento B-spline |
| `Elastix#impact_static` | MR/CT | elastix + IMPACT | Etapa rigida (MI) y B-spline sobre MIND y capas de TotalSegmentator MR |
| `ConvexAdam#coarse` | cualquiera | itk-impact | Inicializacion convexa acoplada global sobre caracteristicas MIND |
| `ConvexAdam#composite` | cualquiera | itk-impact | Busqueda gruesa seguida de refinamiento Adam en una sola app |
| `ConvexAdam#impact_cbct` | CT/CBCT | itk-impact | Pipeline equivalente sobre MIND y segunda capa de TotalSegmentator MR |
| `ConvexAdam#impact_mrct` | MR/CT | itk-impact | Busqueda gruesa sobre cabeza de segmentacion y MIND |
| `FireANTs#syn` | cualquiera | FireANTs | Rigido, afin y deformable tipo SyN o Greedy con Adam riemanniano en GPU |
| `FireANTs#impact` | CT/CBCT | FireANTs + IMPACT | Rigido, afin y SyN guiado por la metrica de caracteristicas profundas |
| `FireANTs#anatomix` | cualquiera | FireANTs + IMPACT | Pipeline anatomix + MIND tratados como volumenes de caracteristicas |
| `FireANTs#impact_mrct` | MR/CT | FireANTs + IMPACT | Rigido, afin y SyN sobre la ultima capa decodificadora y MIND |

## Arquitectura y entrenamiento

IMPACT-Reg no entrena una red neuronal de extremo a extremo: es un marco de registro deformable basado en optimizacion. Cada preset es una aplicacion KonfAI autocontenida que configura un motor externo (`elastix`, `itk-impact` o `fireants`) con una lista de parametros `--set` sobre la configuracion base. La innovacion es la metrica IMPACT, que sustituye a las funciones de intensidad tradicionales por similitud semantica de caracteristicas profundas provenientes de MIND, de TotalSegmentator y de anatomix. Los niveles gruesos usan la ultima capa decodificadora y los finos la cabeza de segmentacion, lo que ayuda a conservar el detalle anatomico y a la vez imponer regularidad geométrica.

El entrenamiento supervisado no aplica, porque las metricas se calculan sobre los volúmenes durante el registro. Los modelos de caracteristicas se cargan preentrenados, algunos de ellos en formato TorchScript desde el repositorio `VBoussot/impact-torchscript-models`. En los presets FireANTs los mapas de caracteristicas se extraen una vez y se reducen a componentes principales antes de la optimizacion para reducir coste en GPU. La salida es siempre el campo de desplazamiento `Transform.h5` sobre la rejilla fija, en milimetros, que mapea cada punto fijo a su correspondiente en la imagen movil. A partir de el, `impact-reg-konfai register` genera la imagen desplazada y permite ensamblar varios presets promediando sus campos en una unica transformacion.

## Capacidades

- Registro deformable no supervisado entre dos volumenes 3D, con modalidades iguales o distintas (MR, CT y CBCT).
- Registro multimodal guiado por metrica semantica IMPACT, lo que permite alinear CT con MR sin dependencia fuerte de la intensidad.
- Registro rigido y afin previo, seguido de refinamiento deformable.
- Seleccion de preset por nombre (`#`) con parametros de configuracion expuestos; `konfai-apps show` lista todos los ajustes.
- Ensamblado de varios presets promediando campos de desplazamiento, util para reducir varianza y obtener mapas de incertidumbre.
- Mascaras opcionales de fija y movil (`FixedMask`, `MovingMask`) para restringir la region de la metrica.
- Salida estandar ITK (`Transform.h5`) directamente consumible por 3D Slicer y por pipelines de imagen medica.
- Integracion interactiva mediante la extension SlicerImpactReg, con pantalla de evaluacion (MAE, Dice y TRE sobre puntos de referencia) y mapa de incertidumbre derivado de un ensamblado.
- No dispone de generacion textual, razonamiento, codigo, tool calling ni capacidad conversacional.

## Casos de uso

- Radioterapia guiada por imagen: registro CT-CBCT del paciente antes de cada fraccion para verificar posicionamiento y ajustar margenes; los presets `ConvexAdam#impact_cbct` y `FireANTs#impact` estan disenados exactamente para este par.
- Fusion diagnostica-terapeutica: alinear una RM de alta resolucion con la planificacion CT de radioterapia; los presets `Elastix#impact_static` y `ConvexAdam#impact_mrct` usan la metrica semantica para el par MR/CT.
- Cirugia y radioterapia de craneo: uso de `Elastix#rigid_bspline` o `FireANTs#syn` para prealistar la imagen y obtener una deformacion suave y physicalmente plausible.
- Preprocesado de cohortes: registro sistematico de exploraciones para construir atlas anatomicos, analisis volumetrico o estudios de seguimiento longitudinal.
- Evaluacion de incertidumbre de registro: ensamblar varios presets (`impact-reg-konfai register` con varios presets) y usar la dispersion de los campos como mapa de incertidumbre en las zonas mas dificiles, tal como implementa SlicerImpactReg.
- Integracion en pipelines de CI o produccion: `impact-reg-konfai` expone una CLI con GPU seleccionable (`--gpu 0`) y `konfai-apps infer` como ejecutor generico, lo que permite automatizar el registro como paso reproducible.
- Investigacion y docencia con 3D Slicer: la extension SlicerImpactReg permite registrar, evaluar MAE/Dice/TRE y visualizar el resultado en la propia escena de Slicer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MAE, Dice o TRE cuantitativas; solo indica que SlicerImpactReg dispone de un panel de evaluacion con MAE frente a una imagen de referencia, Dice frente a segmentaciones de referencia y TRE sobre puntos de referencia emparejados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de optimizacion sobre volumenes 3D con modelos de caracteristicas profundas, el consumo depende del tamano del volumen y del preset.
- GPU recomendadas: los presets FireANTs se recomiendan en GPU (FireANTs permite CPU, pero es lento) y admiten ejecucion con seleccion de dispositivo (`--gpu 0`). Los presets `itk-impact` requieren wheels de itk-impact compilados contra `torch 2.12`, por lo que se necesita instalarlo junto con `pip install impact-reg-konfai "torch==2.12.*"`.
- Cabeza en GPU de consumo: no se especifica una GPU minima; `FireANTs#syn` o `FireANTs#impact` son los presets con mayor probabilidad de correr en GPU de consumo, pero no hay confirmacion en la documentacion disponible.
- Opciones de despliegue: `impact-reg-konfai` (pip), `konfai-apps infer VBoussot/ImpactReg:<preset>`, y la extension SlicerImpactReg en 3D Slicer.
- Latencia y throughput: no disponibles; dependen del preset, del volumen y de la GPU. FireANTs admite ejecucion en CPU pero se indica que es lenta.

## Comparativa con modelos similares

No se han proporcionado comparativas cuantitativas con otros metodos de registro. A modo cualitativo, la propuesta se distingue por agrupar tres motores (Elastix, ConvexAdam y FireANTs) bajo una interfaz comun, por la metrica IMPACT y por la integracion en 3D Slicer. Alternativas del mismo ambito existen (registro clasico en Elastix/ANTs, metodos de aprendizaje profundo como VoxelMorph o TransMorph, herramientas clinicas como NiftyReg o ITK-SNAP), pero no hay datos reproducibles en la informacion proporcionada para construir una tabla comparativa honesta.

| Modelo / enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IMPACT-Reg (VBoussot) | No aplica (optimizacion) | No aplica | Apache 2.0 (presets FireANTs bajo FireANTs License v1.0) | Hugging Face, SlicerImpactReg |
| Alternativas de registro deformable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguage: no genera texto ni codigo, no soporta etiquetas think ni tool calling.
- Requiere instalar dependencias externas con requisitos especificos (`itk-impact` compilado contra torch 2.12; `fireants` bajo FireANTs License v1.0), lo que puede complicar entornos con versiones de torch distintas.
- Los presets `FireANTs#*` dependen de FireANTs y de su licencia v1.0; si se usan, se debe citar y respetar esa licencia ademas de apache-2.0 de IMPACT-Reg.
- Los presets `Elastix#impact_static`, `ConvexAdam#impact_mrct` y `FireANTs#impact_mrct` estan pensados para pares MR/CT; usarlos con otras modalidades puede degradar la correspondencia.
- La calidad del registro depende de la extraccion de caracteristicas y del preprocesado; no se documentan valores esperados de error en la ficha.
- Las versiones de `impact-reg-konfai` anteriores a 1.8.7 leen `main` del repositorio y pueden romperse al moverlo; la ficha recomienda actualizar o fijar el commit `06efc39`.
- Existe un riesgo de dependencia de los modelos de terceros (MIND, TotalSegmentator, anatomix) alojados en `VBoussot/impact-torchscript-models`: la disponibilidad de IMPACT esta ligada a que esos artefactos sigan accesibles.
- No se proporcionan datos de sesgo, dominios anatómicos fuera de craneo/abdomen ni validacion clinica regulatoria; el uso en producción clinica requiere validacion local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VBoussot/ImpactReg
- Libreria KonfAI: https://github.com/vboussot/KonfAI
- Extension SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg
- Video tutorial de SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg/blob/main/Screenshots/SlicerImpactReg-tutorial.mp4
- Paquete `itk-impact`: https://pypi.org/project/itk-impact/
- Paquete `fireants`: https://pypi.org/project/fireants/
- Modelos TorchScript de IMPACT: https://huggingface.co/VBoussot/impact-torchscript-models
- Paper referenciado: arXiv:2508.09823
