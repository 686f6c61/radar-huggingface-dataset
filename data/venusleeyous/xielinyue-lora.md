# venusleeyous/xielinyue-lora

## Resumen

Xielinyue LoRA (谢临月) es un adaptador LoRA de tipo text-to-image desarrollado por el usuario venusleeyous para el modelo base Krea 2. Su función es fijar la identidad visual de un personaje femenino original de novela xianxia, de forma que el modelo base pueda generar retratos coherentes de ese personaje en escenarios modernos y de época. El repositorio incluye cuatro checkpoints del mismo entrenamiento (500, 650, 750 y 1000 pasos), junto con los flujos de trabajo de ComfyUI, las configuraciones de entrenamiento y un conjunto de imágenes de prueba con parámetros documentados.

El adaptador se entrena sobre Krea 2 Raw y se infiere con Krea 2 Turbo INT8, con un único disparador textual (`谢临月`). El tamaño del repositorio es de 0,8 GB, lo que corresponde a los cuatro archivos safetensors del LoRA más los recursos de evaluación. No se trata de un modelo de lenguaje, sino de un adaptador de difusión para generación de imágenes, por lo que muchas de las métricas habituales (parámetros totales, contexto, benchmarks de razonamiento) no aplican y se indican como no disponibles.

La relevancia del proyecto es doble: por un lado, demuestra un flujo de trabajo reproducible de entrenamiento de LoRA de personaje con ai-toolkit y evaluación sistemática por checkpoints; por otro, documenta con transparencia las limitaciones observadas (por ejemplo, que más pasos no implican mejor calidad). Está orientado a un público de habla china y su uso comercial no está especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Krea 2 |
| Parametros totales | no disponible (adaptador LoRA; rank 24, alpha 24) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); condicionamiento textual vía Qwen3-VL 4B |
| Tipos de cuantizacion | qfloat8 en entrenamiento (modelo y text encoder); inferencia con Krea 2 Turbo INT8 |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro checkpoints: step500, step650, step750, step1000) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 insertado sobre el modelo de difusión Krea 2 Raw. El entrenamiento se realizó con ai-toolkit (metadatos de versión 0.13.32), con resolución mixta de 512 y 768 píxeles agrupada por relación de aspecto, batch 1 con acumulación de gradiente 2, optimizador AdamW8bit, learning rate 0,0002 y weight decay 0,0001. La precisión de entrenamiento y guardado fue bf16, con cuantización qfloat8 tanto del modelo como del text encoder. El text encoder no se entrena: se cachean las embeddings de texto asociadas a cada imagen mediante archivos TXT con el mismo nombre.

El conjunto de datos consta de 50 imágenes independientes de generación del personaje, con la referencia de identidad original y las imágenes de entrenamiento mantenidas en privado. En el directorio de entrenamiento aparecen dos copias idénticas de la misma colección (raíz y subdirectorio), de modo que el escaneo recursivo detecta 100 archivos que se expanden a las dos resoluciones; el autor advierte explícitamente que esto no equivale a 100 materiales distintos. Se guardaron checkpoints cada 50 pasos hasta 1000, con caption dropout 0 y muestreo interno desactivado (la evaluación se hizo con ComfyUI de forma independiente).

## Capacidades

- Generación de retratos coherentes de un personaje femenino concreto mediante el disparador `谢临月` en el prompt.
- Transferencia de identidad entre escenarios modernos y de época (vestimenta actual, ropa de estilo hanfu, peinados largos o cortos).
- Control de encuadre y pose mediante prompting: primer plano frontal, perfil, tres cuartos, plano general de cuerpo entero.
- Control de iluminación y estilo fotográfico: luz de ventana, luz lateral de tarde, flash directo nocturno, estética de fotografía cinematográfica.
- Compatibilidad con ComfyUI mediante flujos de trabajo en formato API (`POST /prompt`) y flujos de canvas.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- Capacidad multilingüe limitada al chino en la documentación y los prompts de referencia.

## Casos de uso

- Ilustración de personaje para novela xianxia: generar retratos consistentes del personaje en distintas escenas y vestuarios para acompañar capítulos o material promocional, usando el checkpoint 750 para escenas de época y el 650 para escenas modernas.
- Creación de fichas de personaje: producir un conjunto de imágenes de referencia (frontal, perfil, cuerpo entero) con semillas y prompts fijos, aprovechando la evaluación documentada para mantener la coherencia entre tomas.
- Prototipado de portadas y key art: emplear el LoRA con fuerza 1.0 sobre Krea 2 Turbo para obtener imágenes en 1152 × 1728 (2:3) con 8 pasos de muestreo y CFG 1, un coste de inferencia bajo.
- Integración en pipelines de ComfyUI: importar los flujos API del repositorio y sustituir únicamente la ruta del LoRA para automatizar la generación por lotes desde una aplicación externa.
- Experimentación con estilos superpuestos: combinar el checkpoint 750, que ofrece mayor fijación facial en estilo antiguo, con otros LoRA de estilo para explorar variaciones sin perder la identidad.
- Estudio de metodología de entrenamiento: reutilizar el `config.yaml` y el informe de evaluación como plantilla para entrenar LoRA de personaje con ai-toolkit y comparar checkpoints de forma sistemática.
- Generación de material para redes o comunidades de rol: producir variaciones de vestuario y ambiente del personaje con control de pose e iluminación mediante prompts detallados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una evaluación cualitativa con 25 imágenes generadas bajo condiciones fijas (4 checkpoints × 4 escenas, una repetición con segunda semilla y 5 controles sin LoRA), con seeds 314159 y 271828, 8 pasos de muestreo, CFG 1 y resolución 1152 × 1728, pero sin métricas numéricas de fidelidad de identidad ni comparación cuantitativa con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Krea 2 Turbo INT8 y del text encoder Qwen3-VL 4B en fp8, no solo del LoRA (0,8 GB de repositorio para cuatro checkpoints).
- GPU recomendadas: no especificadas por el autor; el uso de INT8 y fp8 sugiere orientación a GPU con soporte de precisión reducida.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: ComfyUI, con flujos de trabajo API y de canvas incluidos; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles; el muestreo configurado es de 8 pasos con Euler/simple, lo que reduce el coste frente a configuraciones de más pasos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores LoRA de personaje para Krea 2 ni datos comparativos de rendimiento, licencia o disponibilidad frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se basa en 50 imágenes generadas de un personaje ficticio, lo que puede introducir sesgos de representación facial y estética.
- Riesgo de alucinación visual: el autor advierte que las indicaciones de los prompts no garantizan que el modelo implemente todos los detalles solicitados.
- Coherencia de identidad variable: el propio autor señala que más pasos no implican mejor resultado; el checkpoint 1000 muestra un efecto de piel cerosa y no supera de forma estable al 650 o al 750.
- Fuga de elementos de vestuario: los checkpoints se evaluaron para evitar que aparezcan tocados o peinados de época en escenas modernas, pero es un riesgo a vigilar fuera de las condiciones de prueba.
- Idioma: la documentación y los prompts están en chino; el rendimiento con prompts en otros idiomas no está documentado.
- Licencia: no disponible, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Dependencia del modelo base: el LoRA requiere Krea 2 Raw/Turbo, el text encoder Qwen3-VL 4B fp8 y el VAE de Qwen Image; los nombres y versiones exactas deben confirmarse en el entorno local.
- Datos privados: las imágenes de entrenamiento y la referencia de identidad original no se publican, lo que limita la auditoría del dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/venusleeyous/xielinyue-lora
- Informe de evaluación: evaluation_report.md (dentro del repositorio)
- Configuración de entrenamiento: config.yaml (dentro del repositorio)
- Metadatos de evaluación: evaluation.json (dentro del repositorio)
- Checksums: SHA256SUMS (dentro del repositorio)
- Flujo de trabajo por defecto (650): workflows/XieLinyue_Turbo_API.json
- Flujos por checkpoint: workflows/XieLinyue_step500_API.json, workflows/XieLinyue_step650_API.json, workflows/XieLinyue_step750_API.json, workflows/XieLinyue_step1000_API.json
- Flujo de comparación en canvas: workflows/XieLinyue_Turbo_Comparison.json
- Pesos: xielinyue_krea2_step500.safetensors, xielinyue_krea2_step650.safetensors, xielinyue_krea2_step750.safetensors, xielinyue_krea2_step1000.safetensors
