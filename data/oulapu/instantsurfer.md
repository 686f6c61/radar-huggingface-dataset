# oulapu/InstantSurfer

## Resumen

InstantSurfer es una red neuronal multi-tarea desarrollada por el equipo de InstantSurfer (repositorio GitHub de oulap) que, a partir de una unica resonancia magnetica cerebral 3D, estima simultaneamente segmentaciones volumetricas, superficies corticales (blanca y pial), medidas morfometricas y puntuaciones de calidad. La version publicada es la 1.0 (`data_v1.0`) y se distribuye en Hugging Face bajo el identificador `oulapu/InstantSurfer`, con un tamano de repositorio de 1,2 GB en formato PyTorch.

El modelo combina una U-Net 3D residual con una red de grafos que deforma una plantilla cortical hasta ajustarla al escaneo. Se entrena principalmente con imagenes sinteticas de contraste, resolucion y artefactos aleatorizados (domain randomization), lo que permite aplicarlo a protocolos nuevos sin reentrenamiento y a escaneos que los pipelines convencionales manejan mal, como resonancias clinicas de corte grueso o equipos portatiles de campo bajo.

Es relevante porque unifica en un solo paso tareas que tradicionalmente requieren pipelines completos como FreeSurfer, y porque esta pensado explicitamente para estudios poblacionales sobre archivos clinicos heterogeneos. El uso esta restringido a investigacion no comercial y no esta autorizado para uso clinico ni diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D residual seguida de una red de grafos de deformacion de superficie cortical |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de imagen 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MGB Open Access License 1.0 (MGBOA); archivos de FreeSurfer incluidos bajo FreeSurfer Software License |
| Formato de pesos | PyTorch (repositorio de 1,2 GB); entrada en `.nii`, `.nii.gz`, `.mgz` o `.mgh` |
| Version | 1.0 (`data_v1.0`) |
| Modalidad de entrada | una imagen cerebral 3D o varios escaneos de una misma sesion |
| Resolucion de salida | siempre 1 mm, independientemente de la resolucion de entrada |
| Tarea (pipeline) | image-segmentation |

## Arquitectura y entrenamiento

El modelo es una red multi-tarea con dos componentes encadenados. La primera etapa es una U-Net 3D residual que opera sobre el volumen y produce la segmentacion del cerebro, de regiones extracerebrales y de hiperintensidades de sustancia blanca, el registro a MNI y la sintesis de imagenes T1w, T2w y FLAIR a 1 mm. La segunda etapa es una red de grafos que deforma una plantilla cortical y genera las superficies blanca y pial de ambos hemisferios en correspondencia de vertices con fsaverage. A partir de estas salidas se derivan medidas morfometricas (grosor cortical, area, volumen, curvatura y volumenes regionales) y puntuaciones de control de calidad (error de superficie previsto por vertice y Dice previsto por region).

El entrenamiento se basa principalmente en imagenes sinteticas con contraste, resolucion y artefactos aleatorizados mediante domain randomization, de modo que el modelo no necesita reentrenamiento ante un protocolo de adquisicion nuevo. La model card no detalla el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de ajuste con preferencias (RLHF o DPO), que en este dominio no aplican; si se indica que parte de los datos de entrenamiento proceden de los conjuntos ABIDE y ADHD200 (mayoritariamente masculinos) y que los participantes mas jovenes tenian 7 anos. No hay informacion publicada sobre atencion lineal ni decodificacion especulativa.

## Capacidades

- Segmentacion volumetrica 3D del cerebro y de regiones extracerebrales.
- Segmentacion de hiperintensidades de sustancia blanca.
- Registro volumetrico al espacio MNI.
- Sintesis de imagenes T1w, T2w y FLAIR a 1 mm a partir de cualquier contraste de entrada.
- Reconstruccion de superficies corticales blanca y pial de ambos hemisferios en correspondencia de vertices con fsaverage.
- Extraccion de morfometria cortical (grosor, area, volumen y curvatura) y de volumenes regionales.
- Prediccion de error de superficie por vertice y de Dice por region como control de calidad.
- Procesamiento de escaneos de cualquier contraste o resolucion, incluidos cortes gruesos de ambito clinico y equipos portatiles de campo bajo, sin reentrenamiento.
- Modo de sesion que procesa varios escaneos de la misma sesion y aplica umbrales de calidad.
- Sin capacidades de texto, codigo, tool calling, agentes, vision natural ni audio.

## Casos de uso

- Estudios poblacionales de grosor cortical y area superficial sobre archivos clinicos: el modelo procesa directamente resonancias con contrastes y resoluciones heterogeneos y genera medidas en correspondencia con fsaverage, lo que facilita el analisis estadistico de grupos grandes sin pipelines especificos por protocolo.
- Analisis de resonancias de corte grueso o de campo bajo portatil: al reconstruir siempre a 1 mm y entrenarse con domain randomization, es adecuado para escaneos donde las herramientas convencionales fallan; el detalle fino de la salida procede de inferencia, no de la adquisicion.
- Volumetria regional y deteccion automatizada de hiperintensidades de sustancia blanca en cohortes de investigacion, siempre que los resultados se revisen visualmente por muestreo.
- Control de calidad a escala de estudio: las predicciones de Dice por region y de error de superficie por vertice permiten descartar automaticamente escaneos (se recomienda excluir aquellos con Dice medio previsto por debajo de 0,65 o error de superficie medio previsto por encima de 1,25 mm).
- Investigacion de metodos y benchmarking: las salidas de segmentacion, superficie y morfometria sirven como referencia para comparar desarrollos propios y para estudiar robustez de pipelines frente a variaciones de protocolo.
- Reconstruccion exploratoria de imagenes post mortem: cubierta por evidencia cuantitativa en 15 escaneos ex vivo y un cerebro histologico, aunque la model card recomienda revision visual de todos los casos.
- Preprocesamiento para treinar o validar modelos propios: la sintesis de T1w, T2w y FLAIR a 1 mm y el registro a MNI pueden reutilizarse como etapa de normalizacion, sin leer las imagenes sinteticas como si fueran adquisiciones reales.
- Analisis de cambio morfometrico agregado en investigacion, no para evaluar cambios sutiles individuales, dado que la repetibilidad y la sensibilidad al cambio longitudinal no estan establecidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta solo indicadores de calidad internos: correlacion entre error previsto y observado de r = 0,43 a 0,46 dentro de un mismo tipo de escaneo y de r = 0,88 en escaneos clinicos mixtos; en 100 escaneos con tumores, el error de superficie previsto fue considerablemente mayor cerca del tumor frente a la misma imagen con el tumor rellenado digitalmente (sin datos numericos publicados). Tampoco hay cifras publicadas de parametros totales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,2 GB y el modelo procesa volumenes 3D a 1 mm, por lo que se recomienda GPU con al menos 8-16 GB de VRAM segun el tamano de los volumenes; sin datos oficiales.
- GPU recomendadas: no disponible. El codigo depende de PyTorch 2.1 o posterior; modelos de gama profesional como A100 o H100 y de consumo como RTX 4090 o RTX 3090 son candidatos logicos para inferencia de U-Net 3D, pero no hay recomendacion del autor.
- Cabida en GPU de consumo: no confirmado. El tamano del modelo (1,2 GB de pesos) sugiere que deberia caber en tarjetas de consumo recientes, pero el pico de memoria en inferencia 3D no esta documentado.
- Opciones de despliegue: paquete Python `instantsurfer` (`python -m pip install instantsurfer`, Python 3.8 o posterior, PyTorch 2.1 o posterior); ejecucion por lotes por carpeta con `instantsurfer run --i in/ --o ...`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion 3D.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Salida principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InstantSurfer 1.0 | U-Net 3D + red de grafos | no disponible | Resonancia 3D de cualquier contraste y resolucion | Segmentacion, superficies, morfometria y calidad | MGBOA (no comercial) | Hugging Face (`oulapu/InstantSurfer`), GitHub `oulap/InstantSurfer` |
| FreeSurfer | Pipeline de procesamiento clasico | no aplica (no es una red neuronal) | T1w de alta resolucion tipicamente | Superficies y morfometria | FreeSurfer Software License | Distribucion publica estandar |
| Alternativas de segmentacion cerebral basadas en U-Net | Redes convolucionales 3D de un solo contraste | no disponible | T1w principalmente | Etiquetas volumetricas | diversas | no disponible en esta informacion |

No se dispone de comparativas publicadas con numeros de rendimiento frente a otros modelos; las diferencias descritas se basan en caracteristicas de la model card.

## Limitaciones y advertencias

- Sesgo heredado de etiquetas: la mayoria de las etiquetas y referencias de evaluacion provienen de FreeSurfer, de modo que la concordancia con FreeSurfer no equivale a concordancia con la anatomia real.
- Lesiones grandes: las etiquetas cubren hiperintensidades de sustancia blanca, pero no tumores, ictus, resecciones ni malformaciones; en 100 escaneos con tumores el error de superficie previsto fue muy superior cerca del tumor. Ictus, resecciones y malformaciones no se han probado contra una referencia.
- Ninos: no hay precision reportada por separado para lactantes o ninos; los participantes mas jovenes del entrenamiento tenian 7 anos.
- Grupos demograficos: la prediccion de calidad se evaluo en 100 personas blancas, 100 negras y 100 asiaticas, pero sin reportar precision por grupo; dos datasets de entrenamiento (ABIDE y ADHD200) son mayoritariamente masculinos.
- Cambio longitudinal: la repetibilidad y la sensibilidad a cambios sutiles en una misma persona no estan establecidas.
- Escaneos de baja resolucion: la salida es siempre 1 mm; el detalle mas fino que la adquisicion se infiere, no se mide.
- Imagenes sinteticas: las imagenes sinteticas T1w, T2w y FLAIR pueden omitir o alterar patologia y no deben leerse como adquisiciones reales.
- Datos post mortem: la evidencia cuantitativa se limita a 15 escaneos ex vivo y un cerebro histologico; el resto es visual.
- Puntuaciones de calidad imperfectas: la correlacion entre error previsto y observado baja a r = 0,43-0,46 dentro de un mismo tipo de escaneo.
- Privacidad: la version publica contiene pesos, no escaneos ni metadatos, pero algunos datos adquiridos se usaron en el entrenamiento, por lo que no se puede descartar retencion de informacion; no se ha evaluado la inferencia de pertenencia ni la reconstruccion de datos de entrenamiento.
- Uso clinico prohibido: el modelo no es un dispositivo medico y no debe usarse para diagnostico, pronostico, planificacion terapeutica ni ninguna decision sobre un paciente individual.
- Restriccion comercial: uso solo para investigacion no comercial; no permite uso comercial ni por parte de empresas con animo de lucro.
- Recomendaciones operativas: excluir escaneos con Dice medio previsto inferior a 0,65 o error de superficie medio previsto superior a 1,25 mm; revisar visualmente una muestra de resultados y todos los casos post mortem; ajustar por tipo de escaneo y centro en analisis de grupo; cumplir la normativa de privacidad aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/oulapu/InstantSurfer
- Repositorio GitHub: https://github.com/oulap/InstantSurfer
- Licencia MGB Open Access License 1.0: https://github.com/MGB-Open-Science-Program-Office/open-science-license-library/blob/main/Open-Access-License-1.0/mgb-open-access-license-1.0.md
- Paper: *Population brain anatomy from heterogeneous imaging* (manuscrito en preparacion)
- PyTorch: https://pytorch.org/get-started/locally/
