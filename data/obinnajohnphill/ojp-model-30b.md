# obinnajohnphill/OJP-Model-30B

## Resumen

OJP Model v0.3.0-RC3 es un adaptador LoRA de rango 4 publicado por OJP Applications Ltd sobre el modelo fundacional Muse Glimmer 1.5 de 30.000 millones de parametros, en su variante cuantizada para MLX (PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX, unos 9,23 GiB). No se trata de un modelo entrenado desde cero: el repositorio contiene unicamente los tensores del adaptador (16 tensores, 503.808 parametros entrenables) y su configuracion, no los pesos base ni los datos de entrenamiento.

La contribucion del autor se centra en la personalizacion para Apple Silicon: plantilla de chat y prompt de sistema en ingles britanico (en-GB), politica de razonamiento adaptativo, un motor computacional determinista, el protocolo nativo de herramientas ATEM con seis herramientas registradas y un runtime MLX propio. El adaptador se aplica con fuerza 0.25 (escala LoRA efectiva 2.0) sobre la capa 51 del modelo base.

Es relevante como ejemplo de flujo de trabajo de fine-tuning ligero (LoRA de rango 4, 500 iteraciones, checkpoint 100) orientado a inferencia local en macOS arm64. El propio autor lo clasifica como pre-release experimental, no listo para produccion y sin validacion independiente exhaustiva, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 4) sobre transformer Muse Glimmer 1.5; capa adaptada: 51; 8 modulos de proyeccion (`self_attn.{q,k,v,o,gate}_proj` y `mlp.{gate,up,down}_proj`) |
| Parametros totales | 503.808 parametros entrenables en el adaptador; el modelo base tiene 30B (variante cuantizada de ~9,23 GiB) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 512) |
| Tipos de cuantizacion | Checkpoint base en cuantizacion mixta MLX oQe (~9,23 GiB); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (por defecto en-GB, ingles britanico) |
| Licencia | Apache 2.0, con avisos upstream y politica de uso de Muse Glimmer 1.5 |
| Formato de pesos | `adapters.safetensors` (MLX-LM LoRA adapter) + `adapter_config.json` (formato MLX-LM, no PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 16 tensores (`lora_a`/`lora_b`) aplicado exclusivamente a la capa 51 del modelo base Muse Glimmer 1.5 de 30B. El entrenamiento se realizo con 500 iteraciones, seleccionando el checkpoint 100, con optimizador Adam, tasa de aprendizaje 1e-5, tamano de lote 1, semilla 42 y longitud maxima de secuencia 512. En inferencia el adaptador se aplica con fuerza 0.25, lo que corresponde a una escala LoRA efectiva de 2.0.

El `adapter_config.json` es una configuracion MLX-LM, no PEFT, y conserva metadatos de entrenamiento con rutas locales de procedencia. El adaptador solo esta verificado contra el checkpoint cuantizado PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX (vision encoder eliminado); no se ha validado con otras cuantizaciones, pesos en precision completa ni conversiones GGUF. El runtime resuelve el modelo base en `training/checkpoints/muse-glimmer-oqe` relativo a la raiz del repositorio.

## Capacidades

- Generacion de texto en ingles britanico (en-GB) mediante plantilla de chat y prompt de sistema propios.
- Razonamiento adaptativo con niveles configurables (`reasoning="low"` en el ejemplo de la documentacion); el autor menciona una politica de razonamiento adaptativo.
- Motor computacional determinista para calculo aritmetico (ejemplo documentado: `Calculate 4 * 7` y uso de la herramienta `calculate`).
- Protocolo nativo de herramientas ATEM con seis herramientas registradas y ejecucion secuencial.
- Ejecucion local en Apple Silicon mediante MLX 0.33.0 y MLX-LM 0.32.2.
- Capacidades de vision: no disponibles (el checkpoint base verificado tiene el vision encoder eliminado).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente local de calculo determinista en Apple Silicon: el runtime expone una herramienta `calculate` que el modelo invoca mediante el protocolo ATEM, adecuada para tareas aritmeticas donde se quiere evitar la generacion libre de numeros.
- Prototipado de agentes con tool calling en macOS: los seis instrumentos registrados con ejecucion secuencial permiten validar flujos multi-paso antes de migrar a un stack de produccion.
- Investigacion sobre fine-tuning LoRA de rango bajo: el adaptador y su configuracion sirven como referencia reproducible (500 iteraciones, lr 1e-5, lote 1, semilla 42) para estudiar el efecto de adaptar una sola capa.
- Evaluacion de inferencia cuantizada en MLX: el checkpoint base oQe de ~9,23 GiB permite medir consumo de memoria y latencia en equipos con memoria unificada de 16-32 GiB.
- Generacion de texto en ingles britanico: util para contenidos o interfaces que requieren variante en-GB de forma consistente.
- Banco de pruebas de runtime propio: el script `ojp_runtime_rc3_optimised.py` con diagnosticos (`--diagnostics`) y ruta rapida (`fast_path`) permite comparar politicas de razonamiento y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 9,23 GiB para el checkpoint base cuantizado oQe, mas el adaptador (menos de 2 MB) y el overhead del runtime MLX.
- Espacio en disco: aproximadamente 10 GiB libres segun la documentacion de instalacion.
- Plataforma obligatoria: macOS sobre Apple Silicon (arm64), Python 3.12, MLX 0.33.0 y MLX-LM 0.32.2.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de plataforma, solo chips Apple Silicon (serie M). No hay soporte documentado para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: solo en equipos Apple Silicon con memoria unificada suficiente (orientativamente 16 GiB o mas, dado el checkpoint de ~9,23 GiB mas overhead).
- Opciones de despliegue: runtime propio del repositorio de releases (`scripts/install.sh`, `ojp_runtime_rc3_optimised.py`, `ojp_inference.py`) o carga de bajo nivel con `mlx_lm.load(foundation_path, adapter_path=adapter_dir)` y escalado manual de cada modulo `LoRALinear` por 0.25. No es compatible con PEFT, llama.cpp, Ollama ni cargadores LoRA genericos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OJP Model v0.3.0-RC3 (adaptador) | 503.808 entrenables sobre base de 30B | No disponible | MLX-LM LoRA | Apache 2.0 + politica de uso upstream | Publico en HF, 0 descargas, pre-release |
| PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX | 30B (cuantizado oQe, ~9,23 GiB) | No disponible | MLX cuantizado | Apache 2.0 | Publico en HF |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Pesos completos | Apache 2.0 + Muse Glimmer Usage Policy | Publico en HF |

El adaptador no aporta parametros adicionales significativos frente al modelo base; su diferencia radica en la plantilla en-GB, la politica de razonamiento, el motor determinista y el protocolo ATEM. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Pre-release experimental: el autor indica explicitamente que no esta listo para produccion ni validado de forma independiente exhaustiva.
- El repositorio no contiene los pesos fundacionales, los datasets de entrenamiento ni un servidor de inferencia de produccion; el tamano del repo es de 0,0 GB.
- Solo verificado con el checkpoint cuantizado PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX; otras cuantizaciones, pesos completos o GGUF no estan verificados.
- Incompatible con PEFT, llama.cpp, Ollama y cargadores LoRA genericos; requiere MLX-LM y el runtime del autor.
- Dependencia estricta de plataforma: macOS arm64, Python 3.12, MLX 0.33.0 y MLX-LM 0.32.2.
- Longitud maxima de secuencia de entrenamiento de 512 tokens, lo que limita el contexto efectivo esperado aunque el contexto del modelo base no este documentado.
- Solo ingles (en-GB); sin capacidades multilingues declaradas.
- Vision no disponible en el checkpoint base verificado (vision encoder eliminado).
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados que cuantifiquen fiabilidad.
- Restricciones de licencia: Apache 2.0 para las contribuciones de OJP, pero el uso queda sujeto a la Muse Glimmer Usage Policy y a los avisos de terceros incluidos en el repositorio.
- El `adapter_config.json` conserva rutas locales de entrenamiento, lo que puede exponer detalles del entorno de entrenamiento.
- Sin afiliacion con Meta, PokeBench, Apple ni Hugging Face, segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/obinnajohnphill/OJP-Model-30B
- Modelo base cuantizado: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX
- Modelo fundacional upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de releases: https://github.com/obinnajohnphill/ojp-model-releases
- Pagina de release v0.3.0-rc3: https://github.com/obinnajohnphill/ojp-model-releases/releases/tag/v0.3.0-rc3
- Documentacion de instalacion: https://github.com/obinnajohnphill/ojp-model-releases/blob/main/INSTALLATION.md
- Documentacion de compatibilidad: https://github.com/obinnajohnphill/ojp-model-releases/blob/main/COMPATIBILITY.md
- Model card en el repositorio: https://github.com/obinnajohnphill/ojp-model-releases/blob/main/MODEL_CARD.md
- Web del desarrollador: https://ojpapps.com/
