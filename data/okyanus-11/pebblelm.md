# okyanus-11/PebbleLM

## Resumen

PebbleLM (Pebble 1.0) es un paquete de modelos en formato GGUF distribuido por Okyanus-11 como parte de la aplicacion PebbleLM. No es un modelo entrenado desde cero ni un fine-tune propio: es una copia renombrada del checkpoint cuantizado Qwen2.5-1.5B-Instruct de Alibaba Cloud, en concreto la cuantizacion Q4_K_S de bartowski, reempaquetada como `pebble1.0.gguf` (aproximadamente 940 MB). El proyecto anade seis variantes GGUF intercambiables (Q3_K_M, Q4_K_S, Q5_K_S, Q5_K_M, Q6_K y Q8_0) generadas a partir del checkpoint BF16 original.

El objetivo es ofrecer una configuracion de chat local y ligera orientada a CPU, ejecutable con llama.cpp mediante llama-cpp-python y con capa GPU desactivada por defecto en el runtime de PebbleLM. El modelo base tiene 1.543.714.304 parametros y arquitectura Qwen2, con plantilla de chat ChatML y licencia Apache-2.0.

Su relevancia radica en la distribucion y no en la innovacion arquitectonica: facilita el despliegue offline en equipos sin GPU dedicada, con perfiles de Ollama predefinidos, sumas SHA-256 publicadas y una identidad de aplicacion ("Pebble") que se inyecta mediante prompt de sistema en tiempo de ejecucion, no aprendida en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix en las etiquetas del repositorio |

## Arquitectura y entrenamiento

PebbleLM hereda integramente la arquitectura Qwen2 del modelo base Qwen2.5-1.5B-Instruct: un transformer denso de 1.543.714.304 parametros. Okyanus-11 no ha realizado entrenamiento ni fine-tuning; las seis variantes GGUF son alternativas de precision y almacenamiento de los mismos pesos upstream, cuantizadas desde el checkpoint BF16 de Qwen.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se documentan en la informacion disponible. El unico aspecto tecnico propio del proyecto es el empaquetado: renombrado del archivo, publicacion de checksums SHA-256 en `quantizations/SHA256SUMS.txt`, perfiles de Ollama bajo `ollama-config/` (system, template y params) y un script `create_ollama_profile.py` que descarga, verifica y genera un perfil local.

## Capacidades

- Generacion de texto conversacional en formato ChatML, heredada de Qwen2.5-1.5B-Instruct.
- Ejecucion en CPU mediante llama.cpp y llama-cpp-python, con capas GPU desactivadas por defecto en el runtime de PebbleLM.
- Funcionamiento completamente offline una vez descargado el archivo GGUF.
- Compatibilidad con Ollama mediante importacion directa (`hf.co/okyanus-11/PebbleLM:<cuantizacion>`) o mediante perfil local generado por script.
- Identidad de aplicacion "Pebble" aplicada por prompt de sistema en tiempo de ejecucion; no esta contenida en los pesos.
- Capacidades avanzadas del modelo base (tool calling, agentes, multilingue, modos de razonamiento) no estan documentadas en la informacion disponible para este paquete.

## Casos de uso

- Chat local sin GPU: el modelo cabe en ~940 MB en Q4_K_S y se ejecuta sobre CPU con llama.cpp, lo que permite asistentes conversacionales en equipos de escritorio o portatiles sin GPU dedicada.
- Aplicaciones de escritorio offline: el paquete esta pensado como backend del runtime de PebbleLM, de modo que la aplicacion puede distribuir un unico archivo GGUF y un perfil de Ollama sin conexion a Internet.
- Prototipado rapido con Ollama: la importacion directa por etiqueta de cuantizacion permite levantar una instancia de chat en un comando para pruebas de concepto y demos.
- Entornos con recursos muy limitados: la variante Q3_K_M reduce el tamano respecto a Q4_K_S, adecuada para maquinas con poca RAM o almacenamiento.
- Despliegue reproducible con verificacion de integridad: los checksums SHA-256 publicados y el script de perfil permiten validar el archivo antes de servirlo en entornos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece seis variantes del mismo modelo base con pesos identicos en origen, lo que facilita medir el impacto de la precision en calidad y velocidad sobre un mismo checkpoint.
- Automatizacion de chat en pipelines internos sin dependencia de API: al ser Apache-2.0 y offline, puede integrarse en flujos corporativos sin salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un conjunto de prompts de evaluacion en `okyanus-11/PebbleLM-Eval`, pero no se proporcionan puntuaciones numericas.

## Requisitos de hardware

- VRAM: no requiere GPU; el runtime por defecto de PebbleLM desactiva las capas GPU. En Q4_K_S el archivo ocupa aproximadamente 940 MB, por lo que el consumo de RAM ronda ese tamano mas el overhead de contexto.
- GPU recomendadas: no aplica para el objetivo declarado (CPU). Cualquier GPU compatible con llama.cpp podria usarse si se habilitan capas GPU manualmente, pero no hay recomendaciones publicadas.
- GPU de consumo: el modelo cabe en cualquier GPU de consumo por tamano; no obstante, la configuracion distribuida esta orientada a CPU.
- Opciones de despliegue: llama.cpp via llama-cpp-python, Ollama (importacion directa `hf.co` o perfil local con `scripts/create_ollama_profile.py`) y, por el formato GGUF, cualquier runtime compatible con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PebbleLM (Pebble 1.0) | 1.543.714.304 | no disponible | Apache-2.0 | GGUF en Hugging Face y espejo GitHub LFS |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | no disponible | Apache-2.0 | Pesos originales y GGUF de terceros (bartowski) |
| Qwen2.5-1.5B-Instruct-GGUF (bartowski) | 1.543.714.304 | no disponible | Apache-2.0 | Multiples cuantizaciones GGUF |

PebbleLM es funcionalmente equivalente a Qwen2.5-1.5B-Instruct en Q4_K_S, ya que comparte pesos; la diferencia es el empaquetado, el renombrado y los perfiles de Ollama. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo propio de Okyanus-11: es un renombrado del checkpoint cuantizado de Qwen2.5-1.5B-Instruct; la autoria de los pesos corresponde a Alibaba Cloud / Qwen.
- La identidad "Pebble" no esta en los pesos; depende del prompt de sistema del perfil de Ollama. Una importacion directa `hf.co` usa la plantilla de chat embebida y los valores por defecto de Ollama, sin esa identidad.
- Con 1.543.714.304 parametros, la calidad de razonamiento, codigo y conocimiento factual es limitada frente a modelos mayores; riesgo de alucinacion en preguntas factuales.
- La longitud de contexto y los idiomas soportados no se documentan en la informacion disponible.
- Los archivos auxiliares en la raiz del repositorio pueden convertirse en capas extra en el manifiesto de Ollama y provocar el error conocido `no Location header` en versiones afectadas; por eso los perfiles se guardan en `ollama-config/`.
- El error `http: no Location header in response` es un problema del descargador de Ollama (issue #20912, PR #20939 abierto a 28 de diciembre de 2026), no un fallo de checksum del GGUF.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; no hay restricciones adicionales documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/okyanus-11/PebbleLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF upstream: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Showcase (Space): https://huggingface.co/spaces/okyanus-11/PebbleLM-Showcase
- Codigo fuente: https://github.com/okyanus-11/PebbleLM
- Prompts de evaluacion: https://huggingface.co/datasets/okyanus-11/PebbleLM-Eval
- Checksums SHA-256: https://huggingface.co/okyanus-11/PebbleLM/blob/main/quantizations/SHA256SUMS.txt
- Issue de Ollama: https://github.com/ollama/ollama/issues/20912
- Pull request de Ollama: https://github.com/ollama/ollama/pull/20939
