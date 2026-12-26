# Outlier-Ai/Outlier-Nano-4B-MLX-4bit

## Resumen
Outlier Nano 4B MLX 4-bit es una conversion cuantizada a 4 bits en formato MLX de Qwen/Qwen3.5-4B, publicada por Outlier-Ai. El modelo es solo texto: el codificador de vision del modelo base se ha eliminado, y no se ha aplicado ningun ajuste fino ni fusion adicional. Forma parte del nivel "Nano" de la aplicacion Outlier para Mac, que descarga exactamente estos archivos, con un tamano de descarga de 2,37 GB y un minimo de 6 GB de memoria unificada en Apple Silicon.

Resuelve la inferencia local y privada en Macs con poca memoria (etiquetas como `8gb-mac`, `low-ram`, `offline`, `no-cloud` y `on-device`), ofreciendo un punto de entrada ligero de la familia Qwen3.5 con soporte multilingue en 15 idiomas y capacidades de razonamiento y uso de herramientas. La licencia Apache 2.0 del modelo base se mantiene, y el equipo de Outlier solo realizo la conversion de pesos.

El modelo es relevante ahora por dos motivos: se publica como pieza de una cadena de herramientas para escritorio que permite ejecutar conversaciones, function calling y un modo de razonamiento con etiquetas think sin conexion, y porque el repositorio incluye cifras medidas de velocidad y MMLU, aunque estas ultimas provienen de una muestra pequena y no estan verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5`), solo texto; el codificador de vision se ha eliminado |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 (licencia del modelo base) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`); tamano de descarga 2,37 GB; repositorio 4,8 GB |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Qwen3.5 (tipo `qwen3_5`), con 4B de parametros y naturaleza transformer, segun se desprende de las etiquetas y del modelo base Qwen/Qwen3.5-4B. La conversion elimina el codificador de vision, de modo que el modelo resultante es exclusivamente textual. No se ha aplicado ningun procedimiento adicional de entrenamiento o ajuste: ni fine-tuning, ni fusion de pesos, ni RLHF/DPO posteriores sobre esta version.

El proceso aplicado es exclusivamente de conversion a MLX 4-bit, pensada para ejecutarse sobre Metal en Apple Silicon con `mlx-lm`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Existe una etiqueta experimental `combined-v1` que contiene un checkpoint fusionado de mayo de 2026 que no ha superado las pruebas de publicacion de la aplicacion; la rama `main` es la conversion probada de Qwen3.5-4B.

## Capacidades
- Generacion de texto en modo chat y conversacional en 15 idiomas.
- Capacidades de razonamiento mediante modo thinking: la model card menciona etiquetas think.
- Uso de herramientas y function calling (etiqueta `function-calling` y `tool-use`).
- Instrucciones y seguimiento conversacional (etiquetas `instruct` y `chat`).
- Ejecucion local y sin conexion en macOS sobre Apple silicon (`on-device`, `offline`, `private`).
- Inferencia eficiente en memoria reducida (`low-ram`, `8gb-mac`, `edge-ai`).
- No soporta vision: el codificador de vision ha sido eliminado explicitamente.

## Casos de uso
- Asistente de escritorio sin conexion en Mac: integrado en la aplicacion Outlier o mediante `mlx-lm`, el modelo permite conversaciones privadas sin enviar datos a la nube, gracias a que los pesos ocupan 2,37 GB y caben en 6 GB de memoria unificada.
- Automatizacion de tareas locales con function calling: el modelo puede invocar herramientas definidas por el desarrollador (scripts de sistema, lectura de archivos, consultas a APIs locales) sin depender de servicios remotos.
- Chat multilingue en equipo reducido: con soporte en 15 idiomas, es adecuado para asistentes internos que atienden consultas en castellano, ingles, aleman, japones y otros idiomas de la lista sin necesidad de modelos grandes.
- Prototipado de agentes en MacBook Air o Mac mini: al ser un modelo 4B en 4-bit, permite iterar sobre flujos multi-paso y de razonamiento con etiquetas think en hardware de consumo, bajando el coste de experimentacion.
- Clasificacion y resumen de documentos sensibles: al ejecutarse en local, se ajusta a entornos donde no se permite enviar datos a servicios externos, como notas medicas o documentos internos.
- Generacion de codigo asistida en entornos aislados: aunque no hay evaluacion HumanEval publicada, el uso como asistente de autocompletado y explicacion de fragmentos es una aplicacion directa en un portatil sin conexion.
- Educacion y demostraciones offline: util en talleres o aulas sin internet para mostrar conceptos de LLM local y cuantizacion en Apple Silicon.

## Benchmarks y rendimiento

| Test | Resultado | Metodo |
|---|---|---|
| MMLU | 52,0 % (104/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24; no verificado |
| HumanEval | No medido | - |
| SWE-bench Verified | No medido | - |
| Velocidad de decodificacion | 82,3 tok/s | M1 Ultra 64 GB, app 1.11.1025 (2026-12-22), mediana de 3 ejecuciones, prompt de 4.162 tokens mas instrucciones de la app |

El autor indica que, con n=200, la cifra de MMLU puede variar hasta 7 puntos en cualquier direccion. La cifra de MMLU procede de una build anterior y no se ha repetido. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- Memoria unificada minima: 6 GB en Apple Silicon; la aplicacion Outlier indica compatibilidad con Macs de 8 GB (`8gb-mac`).
- Tamano de descarga: 2,37 GB (pesos 4-bit en safetensors MLX); el repositorio completo ocupa 4,8 GB.
- GPU compatibles: series Apple M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), con Metal como backend.
- No cabe en GPU NVIDIA/AMD: el formato MLX es especifico de Apple Silicon y la libreria `mlx-lm`; no se ofrece GGUF ni otros formatos en la informacion disponible.
- Despliegue: `mlx-lm` con `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Nano-4B-MLX-4bit --prompt "Hello" --max-tokens 256`; integracion en la aplicacion Outlier para macOS (y Windows en la app, aunque esta version MLX es para Mac).
- Rendimiento medido: 82,3 tok/s de decodificacion en M1 Ultra de 64 GB con la app 1.11.1025 y prompt de 4.162 tokens. No se dispone de datos de latencia inicial ni throughput en otros modelos de Mac.
- VRAM equivalente: no disponible en formato numerico para GPU NVIDIA; la referencia del autor es 6 GB de memoria unificada minima y 2,37 GB de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Nano 4B MLX 4-bit | 4B (Qwen3.5-4B, 4-bit) | No disponible | MMLU 52,0 % (n=200, no verificado); 82,3 tok/s en M1 Ultra | apache-2.0 | Hugging Face, app Outlier |
| Outlier Lite 9B MLX 4-bit | 9B (familia Qwen3.5, 4-bit) | No disponible | No disponible | No disponible | Hugging Face y app Outlier (gratis) |
| Outlier Quick 26B MLX 4-bit (MoE) | 26B (MoE, 4-bit) | No disponible | No disponible | No disponible | App Outlier (Pro) |
| Outlier Core 27B MLX 4-bit | 27B (4-bit) | No disponible | No disponible | No disponible | App Outlier (Pro) |
| Outlier Plus 397B MLX 4-bit (Qwen3.5-397B-A17B) | 397B (A17B MoE) | No disponible | No disponible | No disponible | App Outlier (Pro), conversion de `mlx-community` |

Los datos de los modelos comparables se han tomado de la model card del propio autor; no se dispone de cifras de rendimiento para ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no se ha documentado ningun analisis de sesgos; al derivar de Qwen3.5-4B hereda los del modelo base, pero no hay informacion especifica en la ficha.
- Alucinacion: al ser un modelo 4B cuantizado a 4 bits, se espera menor fiabilidad que en modelos mayores; el MMLU de 52,0 % con muestra de 200 preguntas no verificado limita la confianza en la evaluacion.
- Limitacion de muestra: el autor advierte que la cifra de MMLU puede desviarse hasta 7 puntos y procede de una build no repetida.
- Vision eliminada: si el caso de uso requiere imagenes, este checkpoint no es apto porque el codificador de vision se ha retirado.
- Idiomas: los 15 idiomas declarados en la tarjeta no implican calidad uniforme; no hay evaluaciones por idioma en la informacion disponible.
- Licencia: apache-2.0, permisiva para uso comercial, pero la atribucion corresponde al modelo base Qwen/Qwen3.5-4B y a los autores originales; Outlier solo convierte los pesos.
- Disponibilidad de plataforma: el formato MLX limita su ejecucion a Apple Silicon; no se aportan pesos GGUF para otros entornos.
- Experimento `combined-v1`: es un checkpoint fusionado que no ha superado las pruebas de publicacion y la aplicacion no lo descarga; no debe usarse en produccion.
- La aplicacion Outlier se distribuye en Mac y Windows, pero solo esta variante MLX corresponde al formato de Mac; el soporte exacto en Windows para estos pesos no se detalla.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos de benchmarks de niveles: https://outlier.host/data/outlier-tier-benchmarks-2026-08/?utm_source=huggingface&utm_medium=modelcard
- Metodologia de benchmarks locales en Mac: https://outlier.host/data/local-ai-benchmarks-mac-2026/?utm_source=huggingface&utm_medium=modelcard
- Outlier Lite 9B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen3.5-397B-A17B 4-bit (mlx-community): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Qwen3.8-27B 4-bit (mlx-community): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
