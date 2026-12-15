# VBoussot/ImpactReg

## Resumen

IMPACT-Reg es un conjunto de presets de registro deformable multimodal de imágenes médicas (MR, CT y CBCT) desarrollado por VBoussot y construido sobre el framework KonfAI. A diferencia de un modelo de red neuronal único, se distribuye como una colección de aplicaciones autocontenidas que combinan tres motores de registro —Elastix, ConvexAdam (itk-impact) y FireANTs— con la métrica de similitud semántica IMPACT, basada en características profundas extraídas de modelos de segmentación y foundation models preentrenados (MIND, TotalSegmentator, anatomix).

El problema que resuelve es el alineamiento de pares de exploraciones de la misma o distinta modalidad, un paso crítico en flujos clínicos como planificación quirúrgica, radioterapia o fusión de imagen. La contribución clave es que la métrica IMPACT permite alinear pares cross-modality (por ejemplo MR contra CT) manteniendo deformaciones suaves y físicamente plausibles, algo que las métricas clásicas de intensidad no consiguen de forma robusta.

Cada preset escribe como salida un campo de desplazamiento (`Transform.h5`, campo ITK en milímetros sobre la rejilla de la imagen fija) y permite ensamblar varios presets promediando sus campos. La licencia es Apache 2.0 y el repositorio tiene un tamaño de 0.0 GB, lo que indica que los pesos de las redes auxiliares se descargan por separado desde `VBoussot/impact-torchscript-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red única: conjunto de presets que orquestan motores de registro (Elastix, ConvexAdam/itk-impact, FireANTs) con métrica IMPACT basada en características profundas de modelos de segmentación preentrenados (MIND, TotalSegmentator, anatomix) |
| Parametros totales | No disponible (no se publican pesos propios; se reutilizan modelos de segmentación externos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen médica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (los presets FireANTs dependen de FireANTs License v1.0) |
| Formato de pesos | No disponible; salida en `Transform.h5` (campo de desplazamiento ITK); modelos de características descargados desde `VBoussot/impact-torchscript-models` |

## Arquitectura y entrenamiento

IMPACT-Reg no entrena una red de registro desde cero. Su arquitectura es una capa de orquestación sobre tres motores de registro deformable: Elastix (registro clásico basado en información mutua y B-splines), ConvexAdam mediante la librería nativa itk-impact (inicialización convexa acoplada gruesa seguida de refinamiento Adam) y FireANTs (registro SyN o Greedy con Adam riemanniano en GPU). La novedad técnica es la métrica IMPACT: en lugar de comparar intensidades, compara características semánticas profundas extraídas de modelos preentrenados como MIND, TotalSegmentator (`TS/M730`) y anatomix, lo que permite alinear pares de distinta modalidad.

Los presets se organizan por motor y par de modalidades: `Elastix#rigid`, `Elastix#rigid_bspline`, `Elastix#impact_jacobian`, `Elastix#impact_static`, `ConvexAdam#coarse`, `ConvexAdam#composite`, `ConvexAdam#impact_cbct`, `ConvexAdam#impact_mrct`, `FireANTs#syn`, `FireANTs#impact`, `FireANTs#anatomix` y `FireANTs#impact_mrct`. Algunos presets extraen las características una sola vez (modo Static) y las reducen a sus componentes principales para acelerar el registro; otros diferencian a través de la red (Jacobian). No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que no es un modelo generativo de lenguaje.

## Capacidades

- Registro deformable multimodal de imágenes médicas: alinea pares MR/CT/CBCT, MR/MR, CT/CT y combinaciones arbitrarias.
- Registro rígido, afín y deformable (B-spline, SyN, Greedy) según el preset seleccionado.
- Inicialización global gruesa (ConvexAdam coarse) y refinamiento fino (Adam, B-spline, SyN).
- Soporte de máscaras opcionales (`FixedMask`, `MovingMask`) para restringir la región de la métrica.
- Ensamblado de presets: promediado de campos de desplazamiento para obtener una transformación combinada.
- Salida estandarizada: campo de desplazamiento ITK en milímetros sobre la rejilla fija (`Transform.h5`).
- Integración con 3D Slicer mediante la extensión SlicerImpactReg, con panel de evaluación (MAE, Dice, TRE) y mapa de incertidumbre a partir de la dispersión del ensamblado.
- Ejecución en GPU (recomendada) o CPU (lenta) para los presets FireANTs.

## Casos de uso

- Fusión MR-CT en planificación de radioterapia: el preset `ConvexAdam#impact_mrct` o `FireANTs#impact_mrct` alinea la RM (mejor contraste de tejidos blandos) sobre la CT de planificación (necesaria para el cálculo de dosis), manteniendo deformaciones suaves gracias a la métrica IMPACT sobre características de TotalSegmentator y MIND.
- Registro de CBCT intraoperatorio con CT preoperatorio: `Elastix#impact_jacobian` o `ConvexAdam#impact_cbct` alinean el CBCT adquirido en quirófano con la CT previa, usando las capas tempranas de `TS/M730` para robustez frente al ruido y artefactos del CBCT.
- Seguimiento longitudinal de lesiones: `Elastix#rigid_bspline` o `FireANTs#syn` registran exploraciones del mismo paciente en distintos momentos para cuantificar cambios de volumen o desplazamiento de órganos.
- Evaluación de incertidumbre en registro clínico: el ensamblado de varios presets y el mapa de incertidumbre de SlicerImpactReg permiten identificar regiones donde los distintos motores discrepan, útil para control de calidad antes de usar la transformación en planificación.
- Integración en pipelines de investigación: la API de línea de comandos (`impact-reg-konfai register`) y el runner genérico (`konfai-apps infer`) permiten procesar lotes de pares de imágenes en scripts automatizados de evaluación o entrenamiento de modelos posteriores.
- Registro guiado por máscaras en anatomías parciales: el soporte de `FixedMask`/`MovingMask` permite restringir el alineamiento a una región de interés (por ejemplo, un órgano concreto) cuando hay campo de visión limitado o artefactos fuera de la zona relevante.
- Desarrollo de herramientas interactivas: la extensión SlicerImpactReg permite a radiólogos y cirujanos ejecutar los presets desde la interfaz de 3D Slicer y visualizar el resultado (imagen movida y transformación) directamente en la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del preset y del tamaño de los volúmenes; los presets FireANTs y los basados en características profundas (IMPACT) requieren GPU para un rendimiento práctico.
- GPU recomendadas: no se especifican modelos concretos. La documentación indica que los presets FireANTs recomiendan GPU (la CPU funciona pero es lenta) y que los presets ConvexAdam requieren `itk-impact` compilado contra torch 2.12.
- Cabe en GPU de consumo: no disponible; no se indica VRAM mínima ni modelos de GPU consumer compatibles.
- Opciones de despliegue: `pip install impact-reg-konfai` con CLI `impact-reg-konfai register`; runner genérico `konfai-apps infer VBoussot/ImpactReg:<preset>`; extensión SlicerImpactReg para 3D Slicer. Dependencias opcionales: `itk-impact` (wheels contra torch 2.12) y `fireants`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|
| IMPACT-Reg | Conjunto de presets sobre Elastix, ConvexAdam y FireANTs con métrica IMPACT | MR, CT, CBCT (multimodal) | Apache 2.0 (FireANTs License v1.0 para presets FireANTs) | Hugging Face (`VBoussot/ImpactReg`), PyPI (`impact-reg-konfai`) |
| Elastix | Motor de registro clásico (información mutua, B-spline) | Multimodal | Licencia propia de Elastix | Uso independiente; IMPACT-Reg lo envuelve |
| FireANTs | Motor de registro deformable GPU (SyN/Greedy, Adam riemanniano) | Multimodal | FireANTs License v1.0 | PyPI (`fireants`); IMPACT-Reg lo envuelve en presets |
| ConvexAdam / itk-impact | Registro convexo acoplado + refinamiento Adam | Multimodal | No disponible | PyPI (`itk-impact`); IMPACT-Reg lo envuelve en presets |

No se dispone de datos de rendimiento comparativo entre estos motores dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni multilingües; la ficha se adapta a un modelo de imagen médica.
- Dependencia de versiones: los presets ConvexAdam requieren `itk-impact` compilado contra torch 2.12; versiones de `impact-reg-konfai` anteriores a 1.8.7 leen `main` y pueden romperse si el repositorio cambia (se recomienda fijar el commit `06efc39` para 1.8.6 o anterior).
- Licencia de FireANTs: los presets FireANTs dependen de FireANTs License v1.0, distinta de Apache 2.0; es necesario citar FireANTs si se usan esos presets.
- Descarga de modelos auxiliares: los presets con IMPACT descargan modelos de características desde `VBoussot/impact-torchscript-models`, lo que añade dependencias de red y almacenamiento no reflejadas en el tamaño del repositorio (0.0 GB).
- Rendimiento en CPU: los presets FireANTs funcionan en CPU pero son lentos; para uso clínico o por lotes se recomienda GPU.
- Sin benchmarks publicados: no hay métricas cuantitativas de precisión (TRE, Dice) en la información disponible, por lo que la evaluación debe hacerse con el panel de SlicerImpactReg o con datos propios.
- Ámbito clínico: es una herramienta de investigación; no se indica validación regulatoria ni uso clínico aprobado.
- Idiomas y sesgos: no aplica en el sentido habitual; el sesgo relevante sería la dependencia de los modelos de segmentación preentrenados (TotalSegmentator, anatomix) en cuanto a anatomías y poblaciones cubiertas por sus datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/ImpactReg
- Repositorio KonfAI: https://github.com/vboussot/KonfAI
- Extensión SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg
- Vídeo tutorial de SlicerImpactReg: https://github.com/vboussot/SlicerImpactReg/blob/main/Screenshots/SlicerImpactReg-tutorial.mp4
- Paquete PyPI impact-reg-konfai: https://pypi.org/project/impact-reg-konfai/
- Paquete PyPI itk-impact: https://pypi.org/project/itk-impact/
- Paquete PyPI fireants: https://pypi.org/project/fireants/
- Modelos de características IMPACT: https://huggingface.co/VBoussot/impact-torchscript-models
- Paper referenciado (arXiv:2508.09823): https://arxiv.org/abs/2508.09823
