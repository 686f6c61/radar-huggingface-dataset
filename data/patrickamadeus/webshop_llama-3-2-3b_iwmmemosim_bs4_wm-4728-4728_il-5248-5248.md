# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5248.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5248.5248` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus. El nombre del repositorio codifica el experimento: un entrenamiento sobre la tarea WebShop (entorno de compra simulada) con un brazo denominado IWM, un tamaño de batch de 4 y un schedule de 5.248 pasos, del que se publican únicamente los pesos en el paso final. El modelo conserva la arquitectura original de Llama 3.2 3B Instruct, un transformer denso de 3.606.752.256 parámetros reales según los safetensors del repositorio.

El interés de esta ficha es acotado: no se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación reproducible vinculado al repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que el estado del optimizador no se publica y que la carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reconstruir el pipeline si se dispone del código y los datos.

La relevancia práctica es limitada para producción: cero descargas, cero likes y ausencia de pipeline declarado en Hugging Face. Debe evaluarse como material de reproducción de un experimento de ajuste fino sobre entornos interactivos (WebShop), no como un asistente general listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2 3B Instruct, sin modificaciones estructurales declaradas) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3, sin que la model card declare ninguna modificación estructural. El fine-tune se ejecutó con batch size 4 durante un schedule de 5.248 pasos, lo que corresponde a 20.992 ejemplos procesados si no hay acumulación de gradientes ni variaciones de batch. El identificador del run es `NR_RUN=srrwsabmemo`, brazo `IWM`, rama `repro/srreal` del repositorio `imagined-experience`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o preferencias.

El dato más relevante del entrenamiento es su vocación de reproducibilidad: la carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, mientras que el estado del optimizador se mantiene en la máquina de entrenamiento y no se publica. Esto implica que un tercero puede reentrenar desde cero con la misma configuración, pero no reanudar el entrenamiento exactamente desde el paso 5.248 sin acceso al optimizador original. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct), aunque el fine-tune puede haber desplazado la distribución hacia la tarea WebShop.
- Razonamiento multi-paso orientado a entornos interactivos de compra simulada (WebShop), presumiblemente con selección de acciones y productos.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; el modelo base lo soporta, pero el fine-tune no lo declara.
- Capacidades de agente: el nombre del experimento (`IWM`, `imagined-experience`) sugiere entrenamiento para interacción con entornos, pero no se detalla el formato de acción.
- Capacidades multilingües: no declaradas; se heredan las del modelo base, sin garantía tras el ajuste.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye configuración, hashes de dataset y commit de git en `resume/`, lo que permite replicar el entrenamiento y verificar resultados en la tarea WebShop.
- Investigación en agentes sobre entornos simulados: el modelo puede emplearse como política inicial en WebShop para estudiar estrategias de compra, selección de productos y navegación de catálogo.
- Comparación de brazos experimentales: al ser un artefacto de un run concreto (brazo IWM, schedule 5.248), sirve como punto de comparación frente a otros brazos del mismo proyecto `imagined-experience`.
- Evaluación de olvido catastrófico: permite medir cuánto del comportamiento Instruct original se conserva tras 5.248 pasos de ajuste sobre una tarea estrecha, comparando contra el modelo base.
- Generación de trayectorias sintéticas: puede usarse para producir interacciones etiquetadas en WebShop que alimenten otros pipelines de entrenamiento o evaluación.
- Docencia y divulgación: como ejemplo de fine-tune de un modelo de 3B con licencia Llama 3.2, es útil para ilustrar el ciclo completo de entrenamiento, publicación de pesos y limitaciones de reproducibilidad cuando no se publica el optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-11 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización de 8 bits; en 4 bits podría caber en 8 GB, aunque sin artefactos oficiales publicados.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, pero requerirían convertir los safetensors a GGUF para las dos últimas; no hay artefactos preconvertidos en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sobre WebShop, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 (aprox.) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente descargado | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3.085.000.000 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y benchmarks públicos |
| Phi-3.5-mini-instruct | 3.820.000.000 (aprox.) | 128.000 tokens | MIT | Hugging Face | Alternativa de 3,8B con licencia MIT y contexto largo |

La comparación con el modelo base es la más informativa: este fine-tune parte de Llama 3.2 3B Instruct y no declara mejoras medibles, por lo que en tareas generales debería comportarse igual o peor que el base, y solo se espera una ventaja en la tarea WebShop, no cuantificada en la información disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas que respalden el rendimiento en WebShop ni en tareas generales, lo que impide validar la calidad del ajuste.
- Riesgo de olvido catastrófico: 5.248 pasos sobre una tarea estrecha pueden degradar las capacidades Instruct del modelo base; no se documenta ninguna evaluación de retención.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2, sin análisis específico tras el fine-tune.
- Riesgo de alucinación: no evaluado; en tareas de compra simulada, las alucinaciones sobre productos o precios son especialmente problemáticas.
- Idiomas: no declarados; el ajuste puede haber reducido el multilingüismo del modelo base.
- Reproducibilidad parcial: al no publicarse el estado del optimizador, no es posible reanudar el entrenamiento desde el paso 5.248, solo replicarlo desde cero con la configuración de `resume/`.
- Licencia Llama 3.2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama" y aceptación de la política de uso aceptable); debe revisarse antes de cualquier despliegue en producción.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; sin pipeline declarado, sin cuantizaciones y sin demos, lo que desaconseja su uso fuera de contextos de investigación.
- Fecha de creación anómala (2026-12-12) en los metadatos de Hugging Face, que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5248.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia de la tarea): no disponible en la información proporcionada.
