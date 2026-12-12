# VBoussot/ImpactReg

## Resumen

IMPACT-Reg es un conjunto de presets para registro deformable de imágenes médicas multimodales (MR, CT y CBCT), desarrollado por VBoussot y construido sobre el framework KonfAI. A diferencia de un modelo neuronal único, se distribuye como una colección de aplicaciones autocontenidas que combinan tres motores de registro (Elastix, ConvexAdam y FireANTs) con la métrica de similitud semántica IMPACT, basada en características profundas extraídas de modelos de segmentación y fundacionales como MIND, TotalSegmentator y anatomix. El objetivo es alinear pares de exploraciones de la misma o distinta modalidad manteniendo deformaciones suaves y físicamente plausibles.

El modelo resuelve un problema clásico en imagen médica: el registro entre modalidades distintas, donde las métricas de intensidad tradicionales fallan porque los niveles de gris no son comparables entre CT y MRI. Al emplear características semánticas profundas, IMPACT-Reg logra alinear estructuras anatómicas aunque la apariencia de los vóxeles difiera. La salida es un campo de desplazamiento (`DisplacementField`) sobre la rejilla de la imagen fija, en formato ITK `Transform.h5` y en milímetros.

Es relevante ahora porque ofrece una vía reproducible y empaquetada (vía `pip install impact-reg-konfai` e integración con 3D Slicer) para tareas de registro que tradicionalmente requerían pipelines artesanales. El repositorio acumula 1687 descargas y se publica bajo licencia Apache 2.0, con un artículo asociado (arXiv:2508.09823).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de presets sobre motores de registro (Elastix, ConvexAdam/itk-impact, FireANTs) con metrica de similitud semantica IMPACT basada en caracteristicas profundas |
| Parametros totales | no disponible (depende de los modelos de caracteristicas subyacentes: MIND, TotalSegmentator, anatomix) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada de imagenes 3D, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | Apache 2.0 (los presets FireANTs dependen de fireants, bajo FireANTs License v1.0) |
| Formato de pesos | Scripts de aplicacion KonfAI; modelos de caracteristicas desde `VBoussot/impact-torchscript-models`; salida en `Transform.h5` (campo de desplazamiento ITK) |

## Arquitectura y entrenamiento

IMPACT-Reg no es un transformer ni un modelo generativo, sino un sistema de registro deformable. Cada preset es una aplicacion KonfAI autocontenida que ejecuta un motor de registro con una configuracion concreta. Los motores son Elastix (registro clasico por informacion mutua y B-splines), ConvexAdam (implementacion nativa itk-impact con inicializacion convexa acoplada y refinamiento Adam) y FireANTs (registro SyN o Greedy con Adam riemanniano en GPU). La innovacion central es la metrica IMPACT, que sustituye o complementa las metricas de intensidad por caracteristicas profundas de modelos de segmentacion preentrenados, permitiendo el registro cruzado entre modalidades.

Los presets se agrupan por par de modalidades y motor. Por ejemplo, `Elastix#impact_static` aplica un estadio rigido por informacion mutua seguido de un B-spline sobre caracteristicas MIND y de la capa `TS/M730` de TotalSegmentator; `FireANTs#anatomix` registra caracteristicas de anatomix y MIND como volumenes de caracteristicas reducidos a sus componentes principales. La extraccion de caracteristicas puede ser estatica (una sola vez) o diferenciada a traves de la red (Jacobiano). No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Registro deformable de imagenes medicas 3D entre pares de la misma o distinta modalidad (MR, CT, CBCT).
- Alineacion multimodal mediante caracteristicas semanticas profundas (MIND, TotalSegmentator, anatomix).
- Presets especializados por par de modalidades: CT/CBCT, MR/CT y pares genericos.
- Ensemble de varios presets promediando sus campos de desplazamiento en una sola transformacion.
- Soporte de mascaras opcionales (`FixedMask`, `MovingMask`) para restringir la region de la metrica.
- Salida de un unico campo de desplazamiento (`DisplacementField`) sobre la rejilla fija en milimetros.
- Integracion con 3D Slicer mediante la extension SlicerImpactReg, con panel de evaluacion (MAE, Dice, TRE) y mapa de incertidumbre a partir de la dispersion del ensemble.
- Ejecucion en GPU (recomendada) o CPU (mas lenta) para los presets FireANTs.

## Casos de uso

- Registro MR-CT en planificacion radioterapica: alinear una MRI de alta resolucion de tejidos blandos con un CT de planificacion mediante `FireANTs#impact_mrct`, de modo que las dosis se calculen sobre el CT pero las estructuras se delineen sobre la MRI alineada.
- Correccion de movimiento entre exploraciones seriadas: usar `ConvexAdam#composite` para alinear dos CT de seguimiento y cuantificar cambios de volumen, aprovechando la inicializacion convexa global que evita minimos locales.
- Registro CBCT-CT en guiado por imagen: el preset `Elastix#impact_jacobian` alinea el CBCT intraoperatorio con el CT preoperatorio usando caracteristicas de TotalSegmentator, adecuado porque el CBCT tiene artefactos que degradan las metricas de intensidad.
- Evaluacion de deformacion en imagenes cardiacas o pulmonares: el ensemble de varios presets promedia campos de desplazamiento y genera un mapa de incertidumbre util para descartar regiones con registro poco fiable.
- Integracion en flujos de investigación con 3D Slicer: SlicerImpactReg permite cargar volumenes de una escena, ejecutar varios presets y devolver la imagen desplazada y la transformacion, con evaluacion Dice y TRE sobre segmentaciones y puntos de referencia.
- Automatizacion en pipelines de investigación: `impact-reg-konfai register` permite encadenar registros por lotes desde linea de comandos, escribiendo solo el campo de desplazamiento para su uso posterior en herramientas ITK.
- Comparacion de motores de registro: al ofrecer tres motores bajo la misma interfaz, permite evaluar Elastix, ConvexAdam y FireANTs sobre el mismo par de imagenes con la metrica IMPACT como denominador comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende de los modelos de caracteristicas (TotalSegmentator, anatomix, MIND) y del tamano de los volumenes 3D.
- GPU recomendadas: no se especifican modelos concretos; los presets FireANTs recomiendan GPU y advierten que la CPU funciona pero es lenta.
- Cabe en GPU de consumo: no disponible; la viabilidad depende del volumen y de los modelos de caracteristicas cargados.
- Opciones de despliegue: paquete `impact-reg-konfai` (CLI `impact-reg-konfai register`), runner generico `konfai-apps infer`, y extension SlicerImpactReg para 3D Slicer.
- Dependencias criticas: los presets ConvexAdam requieren `itk-impact` compilado contra torch 2.12; los presets FireANTs requieren `fireants`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|
| IMPACT-Reg | Presets de registro deformable con metrica semantica | MR, CT, CBCT | Apache 2.0 (FireANTs bajo su propia licencia) | Hugging Face, PyPI, 3D Slicer |
| Elastix | Motor de registro clasico (informacion mutua, B-splines) | Generico | BSD | Open source, ampliamente usado |
| FireANTs | Registro SyN/Greedy con Adam riemanniano en GPU | Generico | FireANTs License v1.0 | Open source |
| ConvexAdam / itk-impact | Registro con inicializacion convexa y refinamiento Adam | Generico | no disponible | PyPI |

IMPACT-Reg se diferencia de estos motores por anadir la metrica semantica IMPACT y empaquetarlos como presets reproducibles; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni codigo; cualquier expectativa en ese sentido es incorrecta.
- El rendimiento del registro depende de la calidad de los modelos de caracteristicas subyacentes (TotalSegmentator, anatomix, MIND); fallos de segmentacion pueden propagarse al campo de desplazamiento.
- Los presets FireANTs dependen de `fireants`, distribuido bajo FireANTs License v1.0, con condiciones propias distintas de la Apache 2.0 del repositorio; revisar antes de uso comercial.
- Los presets ConvexAdam requieren `itk-impact` compilado contra torch 2.12; una version de torch incompatible impide su uso.
- Las versiones de `impact-reg-konfai` anteriores a 1.8.6 leen `main` y pueden romperse si el repositorio cambia; se recomienda fijar el commit `06efc39` o actualizar.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica) ni validacion clinica; el uso en decision clinica requiere validacion independiente.
- No se especifican limitaciones de tamano de imagen ni de resolucion; volumenes muy grandes pueden exceder la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/ImpactReg
- KonfAI (framework): https://github.com/vboussot/KonfAI
- SlicerImpactReg (extension 3D Slicer): https://github.com/vboussot/SlicerImpactReg
- Video tutorial de SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg/blob/main/Screenshots/SlicerImpactReg-tutorial.mp4
- Paquete PyPI impact-reg-konfai: https://pypi.org/project/impact-reg-konfai/
- Paquete PyPI itk-impact: https://pypi.org/project/itk-impact/
- Paquete PyPI fireants: https://pypi.org/project/fireants/
- Modelos de caracteristicas TorchScript: https://huggingface.co/VBoussot/impact-torchscript-models
- Articulo (arXiv): https://arxiv.org/abs/2508.09823
