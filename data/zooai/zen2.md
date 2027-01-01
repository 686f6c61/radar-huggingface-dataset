# zooai/zen2

## Resumen
Zen 2 (7B) en version MLX 4-bit es una cuantizacion de un modelo fundacional denso de 7.000 millones de parametros desarrollado por Hanzo AI y distribuido por Zoo Labs Foundation como edicion abierta para investigacion en DeAI y DeSci. La variante publicada en `zooai/zen2` deriva del checkpoint canonico `zenlm/zen2` en BF16 y ha sido cuantizada a 4 bits en formato MLX affine (`group_size=64`), ocupando 5,85 GB repartidos en cuatro shards de safetensors.

El modelo esta pensado para generacion de texto y conversacion en ingles, chino y otros idiomas, con una ventana de contexto de 32.768 tokens. Su relevancia practica radica en que permite ejecutar un transformer denso de 7B en Apple Silicon con `mlx-lm` o `hanzo-engine`, lo que facilita experimentacion local y despliegues federados sin depender de infraestructura GPU dedicada. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 2 Dense GQA Transformer |
| Parametros totales | 7B (declarado por el autor) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint canonico en BF16 de 16 bits |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 5,85 GB) para MLX |
| Capas / tamano oculto | 28 capas / 3.584 dimensiones ocultas |
| Libreria | MLX (`mlx-lm`, `hanzo-engine`) |
| Tamano del repositorio | 5,9 GB |

## Arquitectura y entrenamiento
Zen 2 emplea una arquitectura transformer densa con atencion de grupo de consultas (GQA), organizada en 28 capas con un tamano oculto de 3.584. Es la segunda generacion de la familia Zen de modelos abiertos, y la variante aqui descrita es un ajuste fino o cuantizacion publicada por Zoo Labs a partir del checkpoint canonico `zenlm/zen2`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni sobre innovaciones tecnicas especificas mas alla de la cuantizacion MLX affine a 4 bits con `group_size=64`, aplicada para reducir el peso a 5,85 GB en Apple Silicon.

## Capacidades
- Generacion de texto y conversacion multirrol, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento (*thinking*), vision, audio, codigo o matematicas especializadas. La model card no documenta estas capacidades.

## Casos de uso
- **Asistente conversacional local en Mac:** desplegar el modelo con `mlx-lm` o `hanzo-engine` para mantener conversaciones multi-turno con hasta 32.768 tokens de contexto sin salir del equipo.
- **Prototipado de investigacion en DeAI y DeSci:** usar la edicion Zoo Labs como base reproducible para experimentos de evolucion federada sobre `zoo.network`.
- **Generacion de texto en ingles y chino:** tareas de redaccion, resumen o traduccion entre ambos idiomas aprovechando el soporte multilingue declarado.
- **Desarrollo de aplicaciones de escritorio con inferencia local:** integrar el modelo en apps para macOS que requieran generacion de texto sin conexion a la nube.
- **Evaluacion comparativa de cuantizaciones:** servir como referencia para medir el impacto de la cuantizacion MLX 4-bit frente al checkpoint BF16 canonico en tareas de generacion.
- **Base para ajuste fino ligero:** partir del modelo cuantizado o del canonico `zenlm/zen2` para adaptaciones especificas en dominios de investigacion abierta, dado el caracter permisivo de la licencia Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware
- **VRAM/espacio en disco estimado:** 5,85 GB de pesos en 4-bit MLX; el checkpoint BF16 canonico requiere aproximadamente el doble (en torno a 14 GB, aunque el dato exacto no esta disponible en la informacion proporcionada).
- **GPU recomendadas:** no disponibles de forma explicita. El modelo esta orientado a Apple Silicon (chips de la serie M) por su formato MLX; no se documenta compatibilidad con NVIDIA A100, H100 ni RTX 4090.
- **Consumo en GPU consumer:** no disponible; el formato y la libreria (`mlx`) apuntan a ejecucion en Mac con memoria unificada, no en GPU de escritorio.
- **Opciones de despliegue:** `mlx-lm generate` y `hanzo-engine serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada. Como referencia cualitativa, los modelos densos de 7B con contexto de 32K y licencia Apache 2.0 suelen compararse con familias como Mistral 7B o Qwen2 7B (el tag `qwen2` aparece en el modelo), pero no hay metricas publicadas que permitan una comparacion rigurosa en esta ficha.

| Aspecto | Zen 2 (7B) MLX 4-bit | Alternativas 7B densas (p. ej. Mistral 7B, Qwen2 7B) |
|---|---|---|
| Parametros | 7B densos | 7B densos |
| Contexto | 32.768 tokens | Variable segun modelo (no contrastado aqui) |
| Rendimiento | No disponible | No disponible en esta ficha |
| Licencia | Apache 2.0 | Apache 2.0 en algunos casos |
| Disponibilidad | Hugging Face (`zooai/zen2`) | No contrastada |

## Limitaciones y advertencias
- **Sesgos conocidos:** no disponibles; no se documenta evaluacion de sesgos.
- **Riesgo de alucinacion:** no cuantificado; como todo modelo generativo de texto sin datos de evaluacion publicados, no se puede garantizar fiabilidad factual.
- **Idiomas:** el soporte multilingue se declara pero no se detalla la calidad por idioma; el chino e ingles son los idiomas etiquetados explicitamente.
- **Cuantizacion:** la version publicada es 4-bit, lo que puede degradar la calidad respecto al checkpoint BF16 canonico; no se proporcionan metricas de dicha degradacion.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio canonico para atribuciones de terceros.
- **Compatibilidad:** el formato MLX limita el despliegue a Apple Silicon; no se documenta portabilidad a otros entornos.
- **Madurez:** el modelo registra 0 descargas y 0 likes en el momento de la ficha; la edicion Zoo Labs es una distribucion de investigacion, no un despliegue con historial de produccion verificado.

## Enlaces
- Hugging Face: https://huggingface.co/zooai/zen2
- Checkpoint canonico: https://huggingface.co/zenlm/zen2
- Licencia: https://huggingface.co/zenlm/zen2/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen2/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
