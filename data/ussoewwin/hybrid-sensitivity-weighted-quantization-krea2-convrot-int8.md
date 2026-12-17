# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Krea2-ConvRot-INT8

## Resumen

HSWQ ConvRot INT8 para Krea2 es una cuantizacion a int8 de un modelo de difusion de texto a imagen derivado de la arquitectura Krea2 (`SingleStreamDiT`), cuyo modelo base original es `black-forest-labs/FLUX.1-Krea-dev`. La publica el usuario `ussoewwin` y aplica su propio metodo, Hybrid-Sensitivity-Weighted Quantization (HSWQ), que combina una lista negra estructural fija, preservacion en float32 de ciertas capas y una clasificacion de sensibilidad por capa en cuatro ejes para decidir que pesos se cuantizan y cuales se protegen.

El objetivo es reducir el peso del checkpoint hasta unos 14,1 GB (13,16 GiB) manteniendo la fidelidad de la trayectoria latente frente al modelo en BF16/FP16. Segun la tabla de benchmarks del autor, el modelo cuantizado obtiene una similitud coseno final media de 0,97671 y un MSE medio de 0,0551 frente al baseline BF16/FP16, sin semillas bifurcadas, lo que mejora los resultados de la cuantizacion ConvRot INT8 nativa (0,95265 de coseno y 0,1119 de MSE).

Es relevante para desarrolladores que ejecutan modelos de difusion Krea2/FLUX en ComfyUI con VRAM limitada, porque permite cargar un checkpoint de menor tamano con una perdida de fidelidad medida y documentada, siempre que se instale el loader especifico de ConvRot INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SingleStreamDiT (modelo de difusion texto a imagen, base FLUX.1-Krea-dev) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de texto a imagen) |
| Tipos de cuantizacion | INT8 tensorwise con rotacion ortogonal Hadamard ConvRot, groupsize=256; capas protegidas en float32 |
| Idiomas soportados | no disponible (el prompt de texto depende del codificador Qwen3-VL-4B) |
| Licencia | other (Civitai Custom para el mix V8SE y FLUX.1-dev Non-Commercial para la base) |
| Formato de pesos | safetensors (`moodyKrea2MixUncensoredV8SEGoes_v8se_hswq_128_covrot_int8.safetensors`, ~14,13 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. Parte de `moodyKrea2MixUncensoredV8SEGoes_v8se_bf16`, un fine-tune de la arquitectura Krea2 (`SingleStreamDiT`) cuyo modelo base es `black-forest-labs/FLUX.1-Krea-dev`. El pipeline de cuantizacion HSWQ aplica una lista negra estructural fija que protege las capas `first.`, `last.`, `mod.`, `norm`, `projector`, `tmlp`, `txtmlp`, `tproj`, `txtfusion` y `bias`, manteniendolas en float32, y cuantiza el resto con ConvRot INT8: rotacion ortogonal Hadamard a lo largo de los canales de entrada, `groupsize=256` e `int8_tensorwise`.

La seleccion de capas sensibles se realiza mediante un ranking compuesto de sensibilidad en cuatro ejes: DualMonitor $E[x^2]$, HistCosine V5, error medido con NVFP4 y SVD Leverage. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que el modelo hereda el entrenamiento del base y del fine-tune originales.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de prompts de texto (pipeline `text-to-image`).
- Integracion con ComfyUI mediante el loader especifico `ComfyUI-HSWQ-Loader-and-Tools` y `comfy_kitchen` para ejecutar ConvRot INT8.
- Compatible con el codificador de texto Krea2 (`Qwen3-VL-4B`, `CLIPType.KREA2`) y el VAE de Krea2.
- Ejecucion con muestreo determinista documentado: 12 pasos, 1024x1024, CFG 1.0, sampler `euler` / `simple`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada; es un modelo generativo de imagen.

## Casos de uso

- Generacion de imagenes fotorrealistas en ComfyUI con VRAM limitada: el checkpoint INT8 de ~14,13 GB reduce el peso frente a BF16/FP16 y permite cargar el modelo en GPUs de 16-24 GB con el loader ConvRot INT8 instalado.
- Pipelines de produccion de imagen por lotes: el muestreo determinista documentado (25 semillas, 12 pasos, 1024x1024) facilita la reproducibilidad y la comparacion de resultados entre ejecuciones.
- Prototipado de estilos fotograficos: el modelo base Krea2 esta orientado a fotorrealismo, por lo que se usa para generar imagenes de referencia y variaciones de estilo a partir de prompts.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso practico para comparar HSWQ ConvRot INT8 frente a ConvRot INT8 nativo en terminos de coseno, MSE y bifurcacion de semillas.
- Investigacion sobre sensibilidad de capas en modelos de difusion: el ranking de cuatro ejes y la lista negra estructural son reproducibles con los scripts publicados en el repositorio HSWQ.
- Generacion de imagenes para entornos de investigacion no comercial: la licencia FLUX.1-dev Non-Commercial y las restricciones del mix V8SE limitan el uso a escenarios de investigacion y evaluacion.

## Benchmarks y rendimiento

Comparativa determinista de 25 semillas sobre trayectorias latentes (`moodyKrea2MixUncensoredV8SEGoes_v8se_bf16`, 12 pasos, 1024x1024, CFG 1.0, `euler` / `simple`):

| Modelo | Coseno final medio (↑) | MSE final medio (↓) | Semillas bifurcadas (↓) | Veredicto de trayectoria |
|---|---|---|---|---|
| BF16 / FP16 original | 1,0000 | 0,0000 | 0/25 (0 %) | Baseline |
| ConvRot INT8 nativo (modelo completo) | 0,95265 | 0,1119 | 2/25 (8 %) | 7/25 misma imagen, 16/25 con deriva |
| HSWQ ConvRot INT8 (`1off`) | 0,97671 | 0,0551 | 0/25 (0 %) | 16/25 misma imagen, 9/25 con deriva |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~14,13 GB (13,16 GiB) en INT8, por lo que se necesita al menos ~14-16 GB de VRAM para cargar los pesos, mas el codificador de texto Qwen3-VL-4B y el VAE.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de checkpoint, encajan GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090 de 16-24 GB) y GPUs de datacenter (A100, H100).
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas, siempre que se instale el loader ConvRot INT8.
- Opciones de despliegue: ComfyUI con `ComfyUI-HSWQ-Loader-and-Tools` y `comfy_kitchen`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ ConvRot INT8 (este) | no disponible | no aplica | Coseno 0,97671; MSE 0,0551; 0/25 bifurcadas | Other (Civitai Custom + FLUX.1-dev NC) | Hugging Face, ~14,13 GB |
| ConvRot INT8 nativo | no disponible | no aplica | Coseno 0,95265; MSE 0,1119; 2/25 bifurcadas | Segun base | Referencia en el benchmark del autor |
| BF16 / FP16 original | no disponible | no aplica | Baseline (coseno 1,0000) | FLUX.1-dev NC + Civitai Custom | Modelo de referencia |

## Limitaciones y advertencias

- Licencia restrictiva: el mix V8SE exige atribucion (`allowNoCredit: false`), limita el uso comercial a `RentCivit`, prohibe derivados (`allowDerivatives: false`) y prohibe cambiar de licencia (`allowDifferentLicense: false`); la base FLUX.1-dev es Non-Commercial.
- El modelo es una cuantizacion: introduce deriva en 9 de 25 semillas segun el propio benchmark, aunque sin bifurcaciones.
- Requiere instalar el loader especifico `ComfyUI-HSWQ-Loader-and-Tools` y `comfy_kitchen`; no funciona con loaders estandar de ComfyUI.
- No se documentan sesgos conocidos, riesgos de alucinacion en texto ni limitaciones de idioma; al ser un modelo de difusion, el riesgo principal es la generacion de contenido inapropiado segun el prompt.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- El checkpoint corresponde a un fine-tune no oficial (Moody Krea 2 Mix V8SE) y no al modelo Krea2 original.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Krea2-ConvRot-INT8
- Repositorio HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion Krea2: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20Krea2.md
- Loader ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Resultados de benchmark: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_krea2_int8.md
- Modelo base FLUX.1-Krea-dev: https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev
- Moody Krea 2 Mix (Civitai): https://civitai.red/models/2731187?modelVersionId=3353325
