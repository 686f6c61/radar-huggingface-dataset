# tysirai/MedSigLIP-448-Figshare

## Resumen

`tysirai/MedSigLIP-448-Figshare` es un clasificador de imagenes medicas multiclase publicado por TysirAI (version v2, actualizada en diciembre de 2026) que combina el encoder visual MedSigLIP-448 de Google, congelado, con una cabeza lineal de regresion logistica entrenada para distinguir tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. El modelo no aloja los pesos del encoder: el grafo los descarga desde `google/medsiglip-448` en un commit fijado (`9cea28a1a1195f665105faa6e8544c112fd960a4`) y verifica su SHA-256; el repositorio solo contiene la cabeza lineal entrenada por TysirAI.

La relevancia practica radica en que demuestra un flujo de trabajo reproducible de ajuste muy economico: un probe lineal sobre caracteristicas preextraidas de MedSigLIP logra una precision equilibrada de 0,961 sobre el fold 1 del protocolo `brain/figshare@v1`, con el encoder completamente congelado y un coste de entrenamiento de una sola GPU NVIDIA L4. Es un ejemplo claro de adaptacion de un modelo fundacional medico multimodal a una tarea de clasificacion concreta sin reentrenamiento del backbone.

La ficha corresponde a un modelo de investigacion (task `medical/classification/multiclass`) distribuido con un pipeline propio (`tysirai`) y sin datos publicados sobre tamano del backbone ni longitud de contexto; todas las metricas disponibles proceden de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual MedSigLIP-448 (google/medsiglip-448) congelado + cabeza lineal de regresion logistica multiclase (scikit-learn, C = 1) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros aparece sin verificar en Hugging Face y el autor advierte de que no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes, sin decodificador de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; no se documenta soporte linguistico) |
| Licencia | Pesos: Health AI Developer Foundations terms of use; codigo: Apache-2.0 (transformers); datos de entrenamiento del probe: CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (la cabeza lineal se distribuye en el repo; el encoder se carga desde `google/medsiglip-448`) |

## Arquitectura y entrenamiento

El modelo es un probe lineal (`probe/1`) sobre las caracteristicas `enc:features` de `tysirai/MedSigLIP-448@v1`, que a su vez es un empaquetado de `google/medsiglip-448`. El backbone, descrito en Sellergren et al., "MedGemma Technical Report" (arXiv:2507.05201, 2025), se entreno originalmente con pares imagen-texto medicos desidentificados y pares imagen-texto naturales. TysirAI congela el encoder y ajusta una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada en la propia cabeza, regularizacion C = 1 y 3 clases (`meningioma`, `glioma`, `pituitary tumor`). La seleccion de C se hizo entre `1e-05`, `0.0001`, `0.001`, `0.01`, `0.1`, `1` y `10` maximizando balanced accuracy sobre 269 filas (grupos de pacientes completos, 10% de las filas) con semilla 0; el ajuste final uso 2.522 filas de los folds 2 a 5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`. El hardware de entrenamiento fue una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

La innovacion metodologica no esta en la arquitectura, sino en el protocolo de evaluacion y reproducibilidad: divisiones por paciente con cinco folds (`brain/figshare@v1`), evaluacion fuera de muestra en el fold 1 y tolerancias de fidelidad explicitas (`cls:probs` atol 0,0001 y rtol 0; `cls:logits` atol 0,001 y rtol 0; `cls:label` atol 0 y rtol 0). La version v2 solo corrige una nota sobre el intervalo de confianza del score; el modelo es identico a v1.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias de tumor cerebral (meningioma, glioma y tumor pituitario) a partir de imagenes RGB.
- Inferencia por lotes: la interfaz acepta un tensor `images` de forma (B, 3, H, W) y devuelve `cls:logits` (B, C), `cls:probs` (B, C, opcional) y `cls:label` (B, int64, opcional).
- Extraccion de caracteristicas del backbone MedSigLIP-448 mediante el slot `enc:features`, reutilizable para otros probes lineales.
- Carga remota con verificacion de integridad: descarga los pesos del encoder desde `google/medsiglip-448` en un commit fijado y comprueba su SHA-256.
- No es un modelo generativo: no dispone de capacidades de texto, razonamiento, agentes, tool calling ni conversacion.
- La card incluye un ejemplo en Python (`tysirai.load`, `model(images=images)`) y un archivo de muestra (`brain/meningioma.jpg`) del repositorio de ejemplos de TysirAI.

## Casos de uso

- Clasificacion auxiliar de tipo de tumor cerebral en investigacion clinica: dado un lote de cortes de RM, el modelo devuelve probabilidades y etiqueta para meningioma, glioma o tumor pituitario, con un coste de inferencia de un unico pase por el encoder visual.
- Experimentacion reproducible con probes lineales: el repo documenta la receta exacta (`medsiglip-448-figshare-v1.yaml`), la rejilla de C y la semilla, lo que permite replicar el ajuste y validar el efecto de distintas cabezas o regularizaciones.
- Evaluacion comparativa de features medicas: al exponer `enc:features`, los investigadores pueden medir la calidad de las representaciones de MedSigLIP-448 frente a otros backbones sobre el split Figshare sin reentrenar el encoder.
- Prototipado rapido de pipelines de clasificacion con requisitos de fichas de fidelidad numericas: las tolerancias declaradas para `cls:logits`, `cls:probs` y `cls:label` sirven como test de regresion al integrar el modelo en infraestructura propia.
- Docencia e ilustracion de arquitecturas probe-backbone: el ejemplo de la card, con `pil_to_tensor` y un solo pase, permite mostrar en practicas el flujo de congelar un encoder y ajustar una cabeza.
- Validacion de que la precision es robusta al agrupar por paciente: los resultados del fold 1 incluyen intervalo 95% (0,943 a 0,977) resampleando por cortes, y la card advierte que un resampleo por paciente da un intervalo mas ancho, lo que sirve para mantener expectativas realistas en uso real.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren al fold 1 (fuera de muestra) del protocolo `brain/figshare@v1`.

| Metrica | Valor | Intervalo / notas |
|---|---|---|
| Balanced accuracy | 0,961 | 95%: 0,943 a 0,977 (resampleo de cortes) |
| Accuracy | 0,961 | — |
| Macro F1 | 0,955 | — |
| Balanced accuracy (validacion de seleccion de C) | 0,9680 | 269 filas, 10% de las filas de entrenamiento agrupadas por paciente |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores: no hay MMLU, HumanEval ni GSM8K porque el modelo no es linguistico, y no se comparan metricas con otros clasificadores publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el recuento de parametros aparece sin verificar y el autor advierte de que no infiere el tamano de los pesos a partir de el.
- GPU recomendadas: no disponible; el entrenamiento del probe se realizo en una unica NVIDIA L4, por lo que el backbone de inferencia deberia caber en GPU de gama datacenter (A100, H100, L4).
- Caben en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo sigue el runtime propio `tysirai` (carga via `tysirai.load("hf://tysirai/MedSigLIP-448-Figshare@v2")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador visual sin decodificador.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repo ocupa 0,0 GB porque solo aloja la cabeza lineal; los pesos del encoder se descargan aparte desde `google/medsiglip-448`.

## Comparativa con modelos similares

No se han documentado comparativas en la informacion proporcionada. A modo de referencia de categoria:

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare | Clasificacion visual multiclase (3 clases) | No disponible | No aplica | Health AI Developer Foundations terms of use | Hugging Face + runtime tysirai |
| google/medsiglip-448 | Encoder vision-lenguaje medico | No disponible | No aplica | Health AI Developer Foundations terms of use | Hugging Face |
| tysirai/MedSigLIP-448@v1 | Encoder visual (wrapper del anterior) | No disponible | No aplica | No especificada como modelo | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no procede una tabla de metricas cruzadas.

## Limitaciones y advertencias

- Solo para investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe utilizarse como herramienta de diagnostico clinico.
- Licencia restringida: los pesos se rigen por Health AI Developer Foundations terms of use, con condiciones que deben revisarse antes de cualquier uso comercial; el codigo asociado es Apache-2.0 y los datos del probe son CC-BY-4.0.
- Dependencia externa: el modelo no funciona de forma aislada; necesita descargar `google/medsiglip-448` en el commit fijado y verificar SHA-256, lo que introduce requisitos de red e integridad en despliegues sin conexion.
- Ambito de clases muy reducido: unicamente meningioma, glioma y tumor pituitario; cualquier otra patologia queda fuera del espacio de etiquetas y el clasificador forzara una de las tres.
- Sesgos y representatividad: la card no publica informacion sobre procedencia, demografia ni composicion del dataset Figshare mas alla de la licencia; no hay analisis de sesgos por subpoblacion.
- Riesgo de sobreajuste en la evaluacion: la precision se mide en un unico fold (fold 1) y el intervalo reportado resamplea cortes, no pacientes; la propia card advierte de que un resampleo por paciente producira un intervalo mas ancho.
- Ausencia de datos tecnicos concretos: no se publican cifras de parametros, cuantizacion, latencia ni rendimiento en produccion, y los pesos del encoder no estan alojados por TysirAI.
- Alucinacion: no aplica como tal al no ser un modelo generativo, pero la cabeza lineal siempre emite una etiqueta y probabilidades aunque la imagen no pertenezca a ninguna de las tres clases.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare
- Encoder original: https://huggingface.co/google/medsiglip-448 (commit `9cea28a1a1195f665105faa6e8544c112fd960a4`)
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025 — https://arxiv.org/abs/2507.05201
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/d19ee87af2abf8545f414125070fe5cd4b8cfd78/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- README y licencias de las muestras: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Dataset del probe: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls (version v1)
