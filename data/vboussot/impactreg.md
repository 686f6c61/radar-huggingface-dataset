# VBoussot/ImpactReg

## Resumen

IMPACT-Reg es un conjunto de presets de registro deformable multimodal de imagenes medicas (MR, CT y CBCT) desarrollado por VBoussot sobre el framework KonfAI. No es un unico modelo de red neuronal, sino una coleccion de configuraciones autocontenidas que orquestan tres motores de registro distintos (Elastix, ConvexAdam via itk-impact y FireANTs) y que utilizan la metrica de similitud semantica IMPACT, basada en caracteristicas profundas extraidas de modelos de segmentacion y modelos fundacionales preentrenados (MIND, TotalSegmentator, anatomix), para alinear pares de imagenes de distinta modalidad manteniendo deformaciones suaves y fisicamente plausibles.

El modelo resuelve el problema del registro de imagenes medicas entre modalidades, un paso critico en radioterapia guiada por imagen, fusion diagnostica y planificacion quirurgica, donde los metodos clasicos basados en intensidad fallan porque el contraste del CT y del MR no es comparable. La propuesta destaca por ofrecer presets listos para produccion con una salida unica y estandarizada (un campo de desplazamiento ITK en milimetros sobre la rejilla de la imagen fija) y por permitir el ensamblado de varios presets promediando sus campos de deformacion.

El repositorio tiene 2337 descargas, licencia Apache 2.0 y pipeline `image-to-image`. El tamano del repositorio es de 0.0 GB, lo que indica que los pesos de las redes de caracteristicas se descargan aparte desde `VBoussot/impact-torchscript-models`. No se dispone de datos sobre arquitectura de red propia, parametros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal unica: conjunto de presets sobre tres motores de registro (Elastix, itk-impact/ConvexAdam y FireANTs) con metrica IMPACT basada en caracteristicas profundas de MIND, TotalSegmentator (TS/M730) y anatomix |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen medica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (los presets FireANTs dependen de FireANTs License v1.0) |
| Formato de pesos | No disponible; salida en `Transform.h5` (campo de desplazamiento ITK en mm); modelos de caracteristicas en TorchScript desde `VBoussot/impact-torchscript-models` |

## Arquitectura y entrenamiento

IMPACT-Reg no entrena una red de registro propia, sino que combina motores de registro existentes con la metrica de similitud semantica IMPACT. Esta metrica extrae caracteristicas profundas de modelos preentrenados de segmentacion y fundacionales: MIND (descriptores de auto-similitud para imagenes medicas), TotalSegmentator en su variante TS/M730 (ultima capa del decodificador en niveles gruesos y cabeza de segmentacion en niveles finos) y anatomix. Con esas caracteristicas se construye una metrica de similitud que permite alinear pares de imagenes de distinta modalidad aunque sus intensidades no sean comparables.

Los tres motores cubren enfoques complementarios. Elastix implementa registro rigido por informacion mutua multirresolucion y refinamiento B-spline, con presets que diferencian a traves de la red (Jacobian) o extraen caracteristicas una sola vez (Static). ConvexAdam (itk-impact nativo) realiza una inicializacion global gruesa convexa acoplada sobre caracteristicas MIND seguida de refinamiento Adam. FireANTs implementa registro rigido, afin y deformable SyN o Greedy mediante Adam Riemanniano en GPU, con presets que usan la metrica IMPACT o las caracteristicas de anatomix reducidas a sus componentes principales. La salida es siempre un campo de desplazamiento en milimetros sobre la rejilla de la imagen fija, y varios presets pueden ensamblarse promediando sus campos.

## Capacidades

- Registro deformable multimodal de imagenes medicas entre MR, CT y CBCT.
- Registro intramodalidad (mismo tipo de imagen) con presets genericos como `Elastix#rigid`, `Elastix#rigid_bspline`, `ConvexAdam#coarse` y `FireANTs#syn`.
- Registro rigido, afin y deformable (SyN o Greedy) segun el motor y el preset.
- Soporte de mascaras opcionales (`FixedMask`, `MovingMask`) para restringir la region de la metrica.
- Ensamblado de presets mediante promediado de campos de desplazamiento para obtener un transform unico y una estimacion de incertidumbre a partir de la dispersion del ensamblado.
- Integracion con 3D Slicer mediante la extension SlicerImpactReg, con panel de evaluacion (MAE contra imagen de referencia, Dice contra segmentaciones de referencia, TRE sobre puntos de referencia emparejados).
- Salida estandarizada en `Transform.h5` (campo de desplazamiento ITK) y generacion de la imagen desplazada derivada.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Radioterapia guiada por imagen: alinear el CBCT diario del paciente con el CT de planificacion mediante `ConvexAdam#impact_cbct` o `FireANTs#impact`, obteniendo un campo de desplazamiento en milimetros que permite recalcular la dosis sobre la anatomia del dia.
- Fusion diagnostica MR-CT: registrar un MR cerebral o abdominal con un CT mediante `Elastix#impact_static` o `FireANTs#impact_mrct`, de modo que las segmentaciones y contornos de organos definidos en una modalidad se transfieran a la otra.
- Planificacion quirurgica y navegacion: usar `FireANTs#syn` o `ConvexAdam#composite` para alinear imagenes preoperatorias con imagenes intraoperatorias, con deformaciones suaves y plausibles gracias a la metrica IMPACT.
- Seguimiento longitudinal de pacientes: registrar exploraciones del mismo paciente en distintos momentos con `Elastix#rigid_bspline` para cuantificar cambios anatomicos o crecimiento tumoral.
- Evaluacion de incertidumbre en registro: ensamblar varios presets (por ejemplo `ConvexAdam#composite` y `FireANTs#impact`) promediando sus campos y usando la dispersion del ensamblado como mapa de incertidumbre en SlicerImpactReg.
- Investigacion en registro multimodal: comparar motores (Elastix, ConvexAdam, FireANTs) y metricas (MIND, TS/M730, anatomix) sobre el mismo par de imagenes con los presets ya definidos, sin reimplementar pipelines.
- Integracion en pipelines de procesamiento por lotes: invocar `impact-reg-konfai register` con uno o varios presets sobre directorios de imagenes NIfTI para generar transformaciones y volumenes desplazados de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; los presets FireANTs recomiendan GPU (la CPU funciona pero es lenta), y los presets ConvexAdam dependen de itk-impact compilado contra torch 2.12.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `impact-reg-konfai` (CLI `register`), `konfai-apps infer` como runner generico, y la extension SlicerImpactReg para 3D Slicer. Dependencias: `itk-impact` (wheels contra torch 2.12) y `fireants` (FireANTs License v1.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Motores / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT-Reg | Conjunto de presets de registro | MR, CT, CBCT | Elastix, ConvexAdam (itk-impact), FireANTs + metrica IMPACT | Apache 2.0 (FireANTs License v1.0 en presets FireANTs) | Hugging Face `VBoussot/ImpactReg`, PyPI `impact-reg-konfai` |
| Elastix | Motor de registro clasico | Cualquiera | Informacion mutua, B-spline | No disponible | No disponible |
| FireANTs | Motor de registro deformable | Cualquiera | SyN, Greedy, Adam Riemanniano en GPU | FireANTs License v1.0 | PyPI `fireants` |
| ConvexAdam (itk-impact) | Motor de registro | Cualquiera | Convexo acoplado + refinamiento Adam | No disponible | PyPI `itk-impact` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos; al tratarse de un modelo de imagen medica, el rendimiento puede variar segun la modalidad, la resolucion y la anatomia de las imagenes de entrada.
- No hay datos publicados de benchmarks ni de tasas de error (TRE, Dice) en la informacion disponible, por lo que no se puede cuantificar la precision esperada.
- Los presets `ConvexAdam` requieren `itk-impact` compilado contra torch 2.12; instalar otra version de torch puede romper la dependencia.
- Los presets `FireANTs` estan sujetos a la FireANTs License v1.0, distinta de Apache 2.0, y requieren citar FireANTs si se usan.
- Las versiones de `impact-reg-konfai` 1.8.6 y anteriores leen `main` directamente y no pueden leerlo tras los cambios; hay que actualizar o fijar el repositorio al commit `06efc39`.
- Los presets FireANTs recomiendan GPU; en CPU funcionan pero son lentos.
- El repositorio tiene 0.0 GB, por lo que los modelos de caracteristicas se descargan por separado desde `VBoussot/impact-torchscript-models`; sin acceso a ese repositorio los presets basados en IMPACT no funcionan.
- No dispone de capacidades de lenguaje, texto ni agentes; su uso esta restringido a registro de imagenes medicas.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/ImpactReg
- Repositorio KonfAI: https://github.com/vboussot/KonfAI
- Extension SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg
- Video de demostracion en Slicer: https://github.com/vboussot/SlicerImpactReg/blob/main/Screenshots/SlicerImpactReg-tutorial.mp4
- Paquete PyPI impact-reg-konfai: https://pypi.org/project/impact-reg-konfai/
- Paquete PyPI itk-impact: https://pypi.org/project/itk-impact/
- Paquete PyPI fireants: https://pypi.org/project/fireants/
- Repositorio de modelos de caracteristicas: https://huggingface.co/VBoussot/impact-torchscript-models
- Paper referenciado (arXiv:2508.09823): https://arxiv.org/abs/2508.09823
