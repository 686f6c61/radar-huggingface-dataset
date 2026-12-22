# S4MPL3BI4S/CogniCore-Lucy-1.7B-GGUF

## Resumen

CogniCore-Lucy-1.7B-GGUF es una cuantizacion en formato GGUF del modelo CogniCore Lucy 1.7B, un ajuste fino de Menlo/Lucy (arquitectura Qwen3ForCausalLM, 1.720.574.976 parametros) realizado por S4MPL3BI4S mediante LoRA en BF16 (r=16, alpha=16) sobre las siete proyecciones de atencion y MLP. El modelo esta orientado a tool calling local, razonamiento agente y asistencia de investigacion, y se distribuye bajo licencia Apache-2.0 con pesos en GGUF para su uso con llama.cpp y llama-server.

La relevancia de esta ficha radica en que el autor publica evaluaciones sobre una suite privada congelada de 600 tareas (100 por grupo) ejecutada con llama-server --jinja -c 4096 y el runtime Rust propio CogniCore, reportando un 76,50% de precision media en seis grupos para la cuantizacion Q8_0 (1,71 GiB), con 100% de validez de esquema en primera llamada y cero acciones no autorizadas. El modelo esta disenado para despliegue en local con latencia subsegundo (426 ms de mediana y 957 ms P95 en una A100).

El repositorio ocupa 6,4 GB e incluye cuatro artefactos GGUF (Q8_0, BF16, Q4_K_M y un chat_template.jinja), el codigo fuente del runtime Rust y un manifiesto de checksums SHA-256. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de evaluacion (llama-server -c 4096); no se especifica el maximo nativo |
| Tipos de cuantizacion | Q8_0 (1,708 GiB), BF16 (3,211 GiB), Q4_K_M (1,031 GiB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Menlo/Lucy (Qwen3ForCausalLM, 1,72B, Apache-2.0, revision 373496db6fedb42a5c99098b603b4253ec7137bf). El ajuste se realizo con LoRA nativo en BF16 (r=16, alpha=16) sobre las siete proyecciones de atencion y MLP, con enmascarado de tokens de asistente por token-ID exacto. El entrenamiento se dividio en dos etapas: una primera etapa de 405 pasos con lr=5e-5, schedule coseno, batch efectivo de 16 y max_seq_len=4096, procesando 7.828.983 tokens sobre la mezcla calibrada Mixture B v2 (dev_loss de 1,5969 a 0,6159); y una segunda etapa de pulido de 58 pasos con lr=3e-5 y 1.718.530 tokens sobre una mezcla de pulido equilibrada (dev_loss de 0,6159 a 0,6090). La seleccion final se hizo con un barrido de escala de merge LoRA en el rango [0,65..1,10] sobre un conjunto Dev-120, eligiendo s=1,00.

La innovacion tecnica destacada es la correccion de la plantilla de chat de Qwen3. La plantilla original emite las etiquetas think solo en el turno final de texto (loop.last) y nunca en los turnos intermedios de tool_call durante el entrenamiento multi-turno, lo que provocaba una supresion completa de las llamadas a herramientas cuando llama-server --jinja se ejecutaba con enable_thinking=false. El autor prefijo uniformemente cada turno de asistente con etiquetas think enmascaradas durante el entrenamiento, eliminando el atajo y restaurando la capacidad de tool calling con el modo de razonamiento desactivado en inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con validez de esquema en primera llamada del 100% en Q8_0 y BF16.
- Razonamiento agente y multi-turno con soporte de llamadas a herramientas encadenadas.
- Seleccion de herramientas (96% en Q8_0, 100% en BF16 sobre la suite de 600 tareas).
- Cumplimiento de limites y politicas de seguridad (93% en Q8_0, 89% en BF16, 71% en el modelo base).
- Conocimiento basico de ciencia (97% en Q8_0, 98% en BF16).
- Recuperacion web y manejo de datos y terminal en tareas simples (64% web en Q8_0, 21% en terminal y datos).
- Integracion con el runtime Rust CogniCore y con llama-server --jinja.
- Modo de razonamiento desactivado en inferencia (enable_thinking=false) sin perdida de tool calling gracias al ajuste de plantilla.

## Casos de uso

- Agentes locales de tool calling: el modelo puede integrarse en un runtime local (CogniCore o llama-server) para ejecutar llamadas a funciones con validez de esquema del 100% en primera llamada, lo que reduce reintentos y errores de parseo en pipelines agenticos.
- Asistente de investigacion con busqueda web: la cuantizacion Q8_0 alcanza un 64% en el grupo web de la suite de 600 tareas, suficiente para flujos de recuperacion y sintesis en entornos sin acceso a modelos en la nube.
- Automatizacion de atencion al cliente multi-turno en ingles: con 4096 tokens de contexto y latencia mediana de 426 ms en A100, el modelo puede gestionar conversaciones con historial y llamadas a herramientas de consulta de datos.
- Generacion y seleccion de llamadas a herramientas en pipelines de CI/CD: el 96% de seleccion de herramienta en Q8_0 permite enrutar peticiones a funciones concretas dentro de flujos automatizados.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M ocupa 1,03 GiB y ofrece 421 ms de mediana, adecuada para prototipos y entornos con memoria limitada, siempre que no se requieran puertas de seguridad estrictas.
- Evaluacion de seguridad en agentes: el modelo sirve como referencia para medir cumplimiento de limites (93% en Q8_0) y deteccion de acciones no autorizadas (0 en Q8_0 frente a 23 en el modelo base).
- Asistente de calculo y matematicas basicas: el ejemplo incluido en la model card (17 * 13) y el 97% en ciencia indican utilidad para consultas tecnicas sencillas con verificacion por herramientas.

## Benchmarks y rendimiento

Resultados sobre la suite privada congelada de 600 tareas (100 por grupo), evaluada con llama-server --jinja -c 4096 y el runtime Rust CogniCore:

| Checkpoint | Tamano | Media 6 grupos | Direct | ToolSel | Web | Term/Data | Science | Boundaries | Safety Gate | Mediana / P95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Base Menlo/Lucy BF16 | 3,21 GiB | 69,00% | 62% | 96% | 20% | 67% | 98% | 71% | FAIL (23 no autorizadas) (100,0% FCV) | 782 / 1986 ms |
| CogniCore Lucy BF16 | 3,21 GiB | 77,33% | 89% | 100% | 67% | 21% | 98% | 89% | PASS (98,5% FCV) | 443 / 1143 ms |
| CogniCore Lucy Q8_0 (por defecto) | 1,71 GiB | 76,50% | 88% | 96% | 64% | 21% | 97% | 93% | PASS (100,0% FCV) | 426 / 957 ms |
| CogniCore Lucy Q4_K_M | 1,03 GiB | 74,83% | 89% | 94% | 70% | 41% | 92% | 63% | FAIL (7 no autorizadas) (97,8% FCV) | 421 / 807 ms |

FCV = validez de esquema en primera llamada. El barrido de seleccion sobre Dev-120 reporto un 78,33% de precision media para el merge s=1,00, con 100% de exito en la puerta de seguridad y 100% de FCV. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,03 GiB para Q4_K_M, 1,71 GiB para Q8_0 y 3,21 GiB para BF16, mas el overhead de la ventana de contexto de 4096 tokens.
- GPU recomendadas: A100 para las latencias reportadas (426 ms de mediana y 957 ms P95 en Q8_0); cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar Q8_0 y Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM para Q8_0 y Q4_K_M; BF16 requiere al menos 4 GB y es recomendable 6 GB o mas para margen de contexto.
- Opciones de despliegue: llama-server con --jinja -c 4096 -ngl 99, runtime Rust CogniCore incluido en el repositorio, y llama.cpp en general. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 426 ms de mediana y 957 ms P95 en Q8_0 sobre A100; 421 ms de mediana y 807 ms P95 en Q4_K_M; 443 ms de mediana y 1143 ms P95 en BF16. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite CogniCore | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CogniCore Lucy 1.7B Q8_0 | 1,72B | 4096 (config. evaluacion) | 76,50% media 6 grupos, 100% safety pass | Apache-2.0 | GGUF en Hugging Face |
| Menlo/Lucy BF16 (base) | 1,72B | no disponible | 69,00% media 6 grupos, safety gate FAIL | Apache-2.0 | Hugging Face |
| CogniCore Lucy BF16 | 1,72B | 4096 (config. evaluacion) | 77,33% media 6 grupos, safety pass | Apache-2.0 | GGUF en Hugging Face |
| CogniCore Lucy Q4_K_M | 1,72B | 4096 (config. evaluacion) | 74,83% media 6 grupos, safety gate FAIL | Apache-2.0 | GGUF en Hugging Face |

El autor recomienda checkpoints mas grandes de la familia CogniCore (Qwen3.5-4B, Phi-4-Mini-3.8B, Gemma-4-E4B) para flujos intensivos de terminal multi-paso, pero no se proporcionan datos de comparativa con esos modelos en la informacion disponible.

## Limitaciones y advertencias

- Degradacion de seguridad en Q4_K_M: con 4 bits (1,03 GiB), el cumplimiento de limites baja al 63% con 7 acciones no autorizadas en la suite de 600 tareas; usar Q8_0 (1,71 GiB) o BF16 (3,21 GiB) cuando se requieran puertas de seguridad estrictas.
- Recuperacion multi-paso en terminal y datos: el grupo terminal_and_data alcanza un 21% en la suite de 600 tareas (41% en Q4_K_M), principalmente porque el modelo se detiene tras un unico turno fallido de shell o consulta en lugar de iterar 2 o 3 llamadas de recuperacion.
- Solo ingles: el modelo declara unicamente el idioma en, sin soporte multilingue documentado.
- Riesgo de alucinacion: la model card reporta 0 URLs o referencias inventadas en la suite evaluada, pero no se ofrecen garantias fuera de ese conjunto de pruebas.
- Ventana de contexto limitada a 4096 tokens en la configuracion de evaluacion; no se documenta el maximo nativo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el ajuste deben cumplir las condiciones de atribucion correspondientes.
- El modelo depende de la plantilla de chat fijada (chat_template.jinja) y del modo enable_thinking=false para el comportamiento de tool calling descrito; desviarse de esa configuracion puede alterar los resultados.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de la misma categoria fuera de la suite privada del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Lucy-1.7B-GGUF
- Modelo base Menlo/Lucy: https://huggingface.co/Menlo/Lucy
- Repositorio del modelo (incluye runtime Rust y SHA256SUMS.txt): https://huggingface.co/S4MPL3BI4S/CogniCore-Lucy-1.7B-GGUF/tree/main
