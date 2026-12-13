# ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1

## Resumen

Thaki-Paxis-Super-27B-AgentRank32-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud, diseñado específicamente para agentes de tool calling que reparan errores en repositorios de código. No es un modelo completo, sino un adaptador PEFT que se monta sobre Qwen/Qwen3.8-27B. Su origen es una recompresión mediante SVD truncada del adaptador Thaki-Paxis-Super-27B-GSPO-v0.1 (rango 96), sin entrenamiento adicional.

El modelo resuelve un problema muy concreto: reducir el coste de almacenamiento y servicio de un adaptador de agente sin perder demasiada capacidad. La aproximación de rango 32 conserva el 99,9% de la norma de Frobenius al cuadrado de la actualización original en los 256 módulos, aunque la equivalencia en espacio de pesos no garantiza el mismo comportamiento. En el conjunto de desarrollo, el adaptador comprimido obtiene un 84,9% de éxito frente al 88,1% del original de rango 96.

Es relevante ahora porque demuestra una vía práctica de compresión de adaptadores de agente para despliegue en producción con vLLM, con un coste de rendimiento medido y acotado (3,1 puntos porcentuales de caída en el conjunto de desarrollo). El modelo base Qwen3.8-27B aporta la arquitectura subyacente, y el adaptador añade capacidad específica de reparación de bugs mediante herramientas de shell y sistema de ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.8-27B (arquitectura híbrida, según la model card) |
| Parámetros totales | No disponible (el adaptador ocupa 1,3 GB en safetensors; el modelo base no se incluye) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B, no especificada) |
| Tipos de cuantización | No evaluado con NVFP4 ni otras cuantizaciones; solo se evaluó BF16 en el modelo base |
| Idiomas soportados | No disponible (la model card está en inglés y coreano, pero no declara idiomas del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y peft-causal-lm/) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha igual a 32, aplicado sobre el modelo base Qwen3.8-27B. Se generó recompresionando cada módulo LoRA del adaptador de rango 96 (Thaki-Paxis-Super-27B-GSPO-v0.1) mediante una aproximación de rango 32 usando QR y SVD truncada, sin matrices densas intermedias. No hubo entrenamiento adicional tras la compresión. Los tensores resultantes mantienen el 99,9% de la norma de Frobenius al cuadrado de la actualización original en el conjunto de los 256 módulos, con un mínimo del 99,7% en el peor módulo.

El adaptador fuente (GSPO, rango 96) fue entrenado previamente sobre el adaptador base HF Super (harness-hub/Qwen3.8-27B-super-adapter) y este, a su vez, sobre tareas públicas de agentes. El entrenamiento del adaptador original incluyó ajuste con GSPO (una variante de optimización de política) para la tarea de reparación de bugs. La evaluación se realizó con el modelo base en BF16, modo thinking desactivado, temperatura 0,8, hasta 20 turnos de herramientas y 4 intentos por tarea, usando vLLM 0.29.0.

## Capacidades

- Reparación de bugs en repositorios Python: el agente recibe una tarea, inspecciona el código con `read_file`, aplica cambios con `write_file`, ejecuta comandos con `bash` y declara el resultado con `claim`.
- Tool calling estructurado: soporta las herramientas `bash`, `read_file`, `write_file` y `claim` en un entorno aislado (sandbox).
- Razonamiento multi-paso: planifica y ejecuta secuencias de hasta 20 turnos de herramientas por episodio, con una media de 9,4 llamadas por episodio.
- Ejecución de comandos de shell: puede lanzar comandos arbitrarios dentro del sandbox para inspeccionar el estado del repositorio o ejecutar pruebas.
- Verificación mediante tests: el éxito se determina por tests ocultos, lo que implica que el modelo debe razonar sobre el comportamiento esperado del código.
- Modo thinking: la evaluación se realizó con thinking desactivado; no se reportan resultados con thinking activado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reparación automática de bugs en CI/CD: el adaptador puede integrarse en un pipeline que, ante un test fallido, lance un agente que inspeccione el repositorio, localice el fallo, aplique un parche y verifique con los tests. Es adecuado porque su entrenamiento y evaluación se centran exactamente en esta tarea.
- Mantenimiento de librerías Python de código abierto: un mantenedor puede delegar la corrección de issues reproducibles a un agente que opere sobre el repositorio en un sandbox, reduciendo el tiempo de triaje.
- Generación de parches para revisión humana: el agente produce cambios en ficheros y los declara con `claim`; un revisor humano valida el parche antes de fusionarlo. El 8,2% de falsos positivos (declara hecho con tests fallidos) exige esta revisión.
- Automatización de tareas de refactorización acotadas: dado que el modelo maneja `read_file` y `write_file`, puede aplicarse a tareas de renombrado, extracción de funciones o actualización de imports con validación por tests.
- Agente de soporte para desarrolladores en entornos controlados: integrado en un IDE o en una plataforma interna, puede recibir una descripción de bug y devolver un parche propuesto junto con la traza de comandos ejecutados.
- Evaluación comparativa de adaptadores comprimidos: sirve como referencia para equipos que investigan compresión de LoRA (SVD truncada) y quieren medir el impacto en tareas de agente con un protocolo reproducible.
- Despliegue económico en vLLM: al ser un adaptador de rango 32 (1,3 GB), permite servir múltiples variantes de agente sobre una misma instancia del modelo base, reduciendo el coste de memoria frente al adaptador de rango 96.

## Benchmarks y rendimiento

Tarea: reparar un bug inyectado en una librería Python mediante las herramientas `bash`, `read_file`, `write_file` y `claim` en un sandbox aislado; el éxito lo determinan tests ocultos. Base BF16 + LoRA, thinking desactivado, temperatura 0,8, hasta 20 turnos, 4 intentos por tarea, vLLM 0.29.0. Solo conjunto de desarrollo (40 tareas, 160 episodios); los autores advierten que es exploratorio.

| Métrica | HF Super (rango 96) | Super GSPO (rango 96, fuente) | Este modelo (rango 32) |
|---|---|---|---|
| Éxito | 76,9% (123/160) | 88,1% (141/160) | 84,9% (135/159) |
| Falsa finalización (declara hecho, tests fallan) | No disponible | 5,6% | 8,2% |
| Llamadas a herramientas por episodio | No disponible | 9,3 | 9,4 |
| Tokens totales por éxito | No disponible | 46k | 49k |

Diferencia pareada en éxito, IC 95% bootstrap por tarea: −3,1 pp [−7,5; +1,3] frente al fuente de rango 96; +8,1 pp [+2,5; +14,4] frente a HF Super. No se pre-registró margen de no inferioridad. Un episodio se perdió por fallo de infraestructura. No hay evaluación en conjunto sellado. El modelo fuente obtuvo 88,1% en desarrollo pero 81,3% en un conjunto sellado, por lo que se espera un rendimiento inferior en tareas no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador pesa 1,3 GB en safetensors; el modelo base Qwen3.8-27B en BF16 requiere aproximadamente 54 GB de VRAM solo para pesos, más overhead de KV cache y activaciones.
- GPU recomendadas: para BF16 se necesitan GPUs de 80 GB (A100, H100) o múltiples GPUs. No se han evaluado cuantizaciones (NVFP4 u otras) que permitirían GPUs consumer.
- ¿Cabe en GPU consumer? No en BF16 con el modelo base completo. Con cuantización del base a 4 bits podría caber en una RTX 4090 (24 GB) o similar, pero el adaptador no ha sido evaluado en ese régimen.
- Opciones de despliegue: vLLM 0.29.0 es el entorno evaluado; el repositorio incluye `serve/serve_vllm.sh` y `serve/example_client.py`. También es compatible con `AutoModelForCausalLM` + PEFT usando la carpeta `peft-causal-lm/`.
- Advertencia crítica de despliegue: con el layout de claves incorrecto, vLLM omite silenciosamente el adaptador y se ejecuta el modelo base. Usar `adapter_model.safetensors` (claves con `...model.language_model.layers...`) para vLLM y `peft-causal-lm/` (claves sin `language_model`) para PEFT.
- Latencia y throughput: no disponibles. Se reportan 49k tokens totales por éxito y 9,4 llamadas por episodio, pero no latencias absolutas.
- Limitación observada: con LoRA sobre esta arquitectura híbrida en vLLM, se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.

## Comparativa con modelos similares

| Modelo | Tipo | Rango LoRA | Éxito (dev) | Falsa finalización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thaki-Paxis-Super-27B-AgentRank32-v0.1 | Adaptador LoRA | 32 | 84,9% | 8,2% | Apache-2.0 | Hugging Face |
| Thaki-Paxis-Super-27B-GSPO-v0.1 | Adaptador LoRA | 96 | 88,1% | 5,6% | Apache-2.0 | Hugging Face |
| HF Super (harness-hub/Qwen3.8-27B-super-adapter) | Adaptador LoRA | 96 | 76,9% | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base completo | — | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia de adaptadores sobre el mismo modelo base, ya que no se dispone de datos de otros adaptadores de agente comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación en conjunto sellado: todos los números provienen del conjunto de desarrollo, consultado repetidamente durante el desarrollo. Los autores advierten que el rendimiento en tareas no vistas será inferior; el modelo fuente cayó de 88,1% a 81,3% en un conjunto sellado.
- Solo evaluado en reparación de bugs Python con thinking desactivado y base BF16. No se ha evaluado con NVFP4 ni otras cuantizaciones, ni con thinking activado.
- Riesgo de contaminación: el adaptador HF Super, punto de partida del modelo fuente, se entrenó con conjuntos públicos de tareas de agente, por lo que algunos repositorios de evaluación podrían haberse visto antes.
- Falsa finalización del 8,2%: en casi uno de cada doce episodios el agente declara la tarea completada cuando los tests fallan. Requiere verificación externa obligatoria en producción.
- Inestabilidad en concurrencia: con LoRA sobre esta arquitectura híbrida en vLLM se han observado salidas distintas bajo peticiones concurrentes frente a secuenciales.
- Riesgo de despliegue silencioso del modelo base si el layout de claves no coincide; verificar siempre que el adaptador se carga.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado más allá de la falsa finalización reportada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deriva de Qwen3.8-27B y harness-hub/Qwen3.8-27B-super-adapter (ambos Apache-2.0); consultar el fichero `NOTICE`.
- Idiomas soportados no declarados; no se garantiza comportamiento multilingüe.
- Longitud de contexto no especificada para el adaptador; depende del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1
- Modelo fuente (rango 96): https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de partida: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
