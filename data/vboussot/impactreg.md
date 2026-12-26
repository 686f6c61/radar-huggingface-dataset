# VBoussot/ImpactReg

## Resumen

IMPACT-Reg es una coleccion de presets de registro deformable multimodal (MR, CT y CBCT) desarrollada por VBoussot sobre el framework KonfAI. No es un unico modelo de red neuronal, sino un conjunto de aplicaciones autocontenidas que orquestan tres motores de registro distintos —ConvexAdam, Elastix y FireANTs— y que utilizan la metrica de similitud semantica IMPACT como senal de alineamiento. IMPACT obtiene caracteristicas profundas de modelos de segmentacion y modelos fundacionales preentrenados (MIND, TotalSegmentator, anatomix), lo que permite alinear pares de imagen de distinta modalidad manteniendo deformaciones suaves y fisicamente plausibles.

El repositorio se publica bajo licencia Apache-2.0, con 12.914 descargas y actualizacion el 25 de diciembre de 2026. La salida de cada preset es un campo de desplazamiento (`Transform.h5`, campo ITK en milimetros que mapea un punto fijo a su correspondiente en la imagen movil); el usuario puede derivar la imagen movida y combinar varios presets mediante ensamblado por media de campos. Su relevancia actual radica en que cubre el caso especialmente dificil del registro intermodal (por ejemplo, MRI a CT) con presets reproducibles y una extension de 3D Slicer (SlicerImpactReg) para flujos clinicos y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal unica: preset de registro deformable que combina motores Elastix, ConvexAdam (itk-impact) y FireANTs con la metrica IMPACT (caracteristicas de MIND, TotalSegmentator y anatomix) |
| Parametros totales | No disponible (depende de los modelos de caracteristicas referenciados en `VBoussot/impact-torchscript-models`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el equivalente operativo es el volumen 3D de imagen medica; la ventana espacial depende del preset y del fichero NIfTI) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los presets FireANTs usan la FireANTs License v1.0, que se distribuye en el `NOTICE`) |
| Formato de pesos | Salida en HDF5 (`Transform.h5`, campo de desplazamiento ITK en mm); modelos de caracteristicas en TorchScript; entradas en NIfTI (`.nii.gz`) |

## Arquitectura y entrenamiento

IMPACT-Reg no entrena una red de registro desde cero: hace de pegamento de tres motores de registro deformable y los combina con la metrica IMPACT. El detalle por motor es el siguiente. Elastix ejecuta alineamiento rigido por informacion mutua multirresolucion y, opcionalmente, refinamiento B-spline; en sus variantes con IMPACT, la etapa B-spline se apoya en capas tempranas de TotalSegmentator (`TS/M730`) diferenciadas a traves de la red (Jacobiano) o en caracteristicas extraidas una sola vez (modo Static). ConvexAdam (itk-impact) aporta una inicializacion global acoplada convexa sobre caracteristicas MIND seguida de refinamiento Adam. FireANTs implementa suedocomponentes rigida, afin y deformable SyN/Greedy con Adam Riemanniano en GPU, y admite las variantes guiadas por IMPACT o por anatomix.

El repositorio no declara datos de entrenamiento propios ni proceso RLHF/DPO. Los conocimientos residen en los modelos de caracteristicas preentrenados: MIND, TotalSegmentator (en concreto `TS/M730`) y anatomix, servidos desde `VBoussot/impact-torchscript-models`. La innovacion tecnica principal es el uso de similitud semantica (caracteristicas profundas de modelos de segmentacion y modelos fundacionales) como metrica de registro, en lugar de similitud de intensidad o de informacion mutua pura, lo que hace viable el registro intermodal y la produccion de deformaciones con regularidad fisica plausible. El diseno por presets (mas de una docena de combinaciones documentadas) permite ademas ensamblar varios de ellos promediando sus campos de desplazamiento.

## Capacidades

- Registro deformable multimodal entre resonancia magnetica (MR), tomografia computarizada (CT) y tomografia de haz conico (CBCT).
- Registro intra-modal y inter-modal con presets especificos por combinacion (`MR/CT`, `CT/CBCT` o cualquier par).
- Etapas rigida, afin y deformable (B-spline en Elastix, refinamiento Adam en ConvexAdam, SyN/Greedy en FireANTs).
- Metrica de similitud semantica IMPACT basada en caracteristicas profundas de MIND, TotalSegmentator y anatomix.
- Entrada opcional de mascaras fijas y moviles (`FixedMask`, `MovingMask`) para restringir la region sobre la que se calcula la metrica.
- Alineamiento global grueso acoplado-convexo (`ConvexAdam#coarse`, `ConvexAdam#impact_mrct`).
- Salida estandarizada como campo de desplazamiento ITK (`Transform.h5`, mm) sobre la malla fija; el movimiento de la imagen se deriva de dicho campo.
- Ensamblado de varios presets promediando sus campos de desplazamiento.
- Soporte de ejecucion en CPU y GPU (GPU recomendada para FireANTs; el runner admite `--gpu 0`).
- Integracion con 3D Slicer mediante la extension SlicerImpactReg, con evaluacion MAE, Dice, TRE y mapa de incertidumbre derivado de la dispersion del ensamblado.
- No soporta generacion de texto, razonamiento, codigo, chat, tool calling ni agentes; es una herramienta de image-to-image para imagen medica.

## Casos de uso

- Alineacion de MRI a CT en planificacion radioterapia: usar `FireANTs#impact_mrct` o `Elastix#impact_static` para transferir contornos de organos de CT a MRI (o al reves), con deformaciones suaves adecuadas para estructuras anatomicas.
- Guiado por imagen en intervencion con CBCT: `ConvexAdam#impact_cbct` o `FireANTs#impact` (CT/CBCT) permiten alinear CBCT intraoperatorio con CT preoperatorio, donde la informacion mutua funciona mal por la disparidad de contraste.
- Evaluacion cuantitativa de registro en investigacion: SlicerImpactReg calcula MAE, Dice y TRE con landmarks emparejados, y la extension anade mapa de incertidumbre por dispersion del ensamblado, util para validar estudios de registro.
- Propagacion de segmentaciones entre modalidades: registrar la MRI al CT y aplicar el campo sobre las segmentaciones del CT (o viceversa) elimina la necesidad de anotar manualmente cada modalidad.
- Ensamblado para robustez: pasar varios presets (`ConvexAdam#composite`, `FireANTs#syn`, `Elastix#rigid_bspline`) a un solo comando `impact-reg-konfai register` y obtener una transformacion combinada mas robusta que cualquier preset aislado.
- Integracion en pipelines de IA radioterapica: la interfaz `konfai-apps infer VBoussot/ImpactReg:<Preset>` permite encadenar el registro como paso previo en scripta de preprocesado o de imagenes medicas.
- Registro de imagenes con mascaras restrictivas: en casos de campo pequeno o dominios anatomicos parciales, `FixedMask` y `MovingMask` restringen la metrica a la region de interes y evitan que la deformacion se guie por tejido irrelevante.
- Usado como referencia metodologica en desarrollos con IMPACT: sirve de base para quien quiera combinar un motor propio con las caracteristicas de TotalSegmentator o anatomix.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

El autor menciona unicamente en la model card que SlicerImpactReg incluye un panel de evaluacion con MAE contra imagen de referencia, Dice contra segmentaciones de referencia y TRE sobre landmarks emparejados, pero no se han encontrado cifras concretas de dichas metricas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del motor y del preset: los presets Elastix esencialmente son CPU (las variantes con IMPACT requieren cargar los modelos de caracteristicas, que pueden usar GPU); los presets ConvexAdam dependen de `itk-impact` (ruedas contra torch 2.12); los presets FireANTs usan GPU por defecto y la CPU es posible pero lenta.
- GPU recomendadas: no se listan modelos concretos; la unica indicacion del autor es que FireANTs requiere GPU recomendada, y que el comando de registro acepta un parametro `--gpu`. Para los modelos de caracteristicas de TotalSegmentator y anatomix se asume una GPU de rango consumer o de centro de datos, sin cifra exacta de VRAM publicada.
- Cabe en GPU consumer: si, segun la indicacion de que FireANTs esta pensado para GPU; no se especifica cual ni cuanta memoria requiere.
- Opciones de despliegue: paquete Python `impact-reg-konfai` (version 1.8.7 o superior recomendada), runner generico `konfai-apps`, extension de 3D Slicer `SlicerImpactReg` y dependencias externas `itk-impact` (torch 2.12) y `fireants`.
- Latencia y throughput estimados: no disponibles. El autor advierte solo que en FireANTs la CPU funciona pero es lenta.

## Comparativa con modelos similares

| Modelo | Tipo | Multimodalidad | Motor / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VBoussot/ImpactReg | Coleccion de presets de registro | MR, CT, CBCT | Elastix, ConvexAdam, FireANTs + metrica IMPACT | Apache-2.0 (FireANTs License v1.0 en sus presets) | Hugging Face + Slicer |
| Elastix (standalone) | Motor de registro | Depende de metrica (informacion mutua por defecto) | B-spline clasico | Depende de la distribucion | Estandar de facto |
| FireANTs (standalone) | Registro difeomorfico | Intra e intermodal | SyN / Greedy differentiable | FireANTs License v1.0 | PyPI / GitHub |
| ConvexAdam (standalone) | Registro deformable | Intra e intermodal | Coarse convexo + Adam | No disponible | Via itk-impact |

Nota: IMPACT-Reg no copia estos motores, los llama a traves de su API publica y anade la metrica IMPACT. No se dispone de cifras publicadas de precision para comparar directamente con las alternativas.

## Limitaciones y advertencias

- IMPACT-Reg no es una red unica sino un envoltorio de motores externos: la calidad del registro hereda las limitaciones de Elastix, ConvexAdam o FireANTs segun el preset elegido.
- No se han publicado metricas de benchmarks; la evaluacion recae en el usuario (MAE, Dice, TRE en SlicerImpactReg).
- No hay datos sobre sesgos. En imagen medica el sesgo viene determinado por los datos con los que se entrenaron TotalSegmentator, anatomix y MIND, no del propio repositorio.
- No hay informacion sobre idiomas, cuantizacion ni tamano de los modelos de caracteristicas; el repositorio ocupa 0.0 GB, los pesos viven en modelos externos (`VBoussot/impact-torchscript-models`).
- Restriccion de versiones relevante en produccion: los presets ConvexAdam requieren `itk-impact` compilado contra `torch==2.12.*`; las versiones 1.8.6 y anteriores de `impact-reg-konfai` leen `main` y no funcionan actualmente, hay que fijar el commit `06efc39` o actualizar a 1.8.7+.
- Los presets FireANTs usan la FireANTs License v1.0, distinta de Apache-2.0; hay que citar FireANTs en publicaciones y cumplir su terminos aunque el repositorio principal sea Apache-2.0.
- Los presets con IMPACT descargan modelos de caracteristicas en tiempo de ejecucion, lo que exige red y espacio de almacenamiento adicional.
- Aunque el codigo es Apache-2.0, el uso en produccion clinica puede quedar sujeto a normativa de dispositivos medicos no contemplada por el autor.
- Las imagenes deben ser NIfTI y estar en el mismo espacio fisico de referencia para que el campo de desplazamiento ITK resultante sea interpretable.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/ImpactReg
- Paper (arXiv:2508.09823): https://arxiv.org/abs/2508.09823
- KonfAI (framework): https://github.com/vboussot/KonfAI
- Extensión 3D Slicer SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg
- Video tutorial de SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg/blob/main/Screenshots/SlicerImpactReg-tutorial.mp4
- Paquete `impact-reg-konfai` (PyPI): https://pypi.org/project/impact-reg-konfai/
- Paquete `itk-impact` (PyPI): https://pypi.org/project/itk-impact/
- Paquete `fireants` (PyPI): https://pypi.org/project/fireants/
- Modelos de caracteristicas IMPACT: https://huggingface.co/VBoussot/impact-torchscript-models
