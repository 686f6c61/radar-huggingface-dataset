# praneshkumarc/iac-drift-guard-qwen2.5-coder-7b-gguf

## Resumen

IaC Drift Guard es un ajuste fino (QLoRA) de Qwen2.5-Coder-7B-Instruct orientado a una tarea muy concreta: el triaje de *drift* en infraestructura como codigo (Terraform y OpenTofu). Dado el estado declarado y el estado observado de un recurso, el modelo responde con un JSON que indica severidad, categoria, accion correctiva y ruta objetivo. Lo publica el desarrollador independiente praneshkumarc como una de las piezas del proyecto IaC Drift Guard (repositorio en GitHub), que combina reglas deterministas, este modelo y comprobaciones con OPA.

El modelo se distribuye unicamente en formato GGUF cuantizado a Q8_0 (8,1 GB) para ejecutarse con llama.cpp, incluso en CPU. Es un ajuste de 600 pasos con rango 16 sobre el checkpoint de 4 bits de Qwen2.5-Coder-7B-Instruct, entrenado con 2.400 ejemplos sinteticos del dataset Snaseem2026/iac-drift-pairs. Su relevancia es acotada pero practica: cubre tipos de recurso que las reglas no contemplan, con un consumo de memoria de unos 9 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server con `-c 4096`) |
| Tipos de cuantizacion | Q8_0 (unica version publicada; el autor descarta Q4_K_M por degradar las respuestas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`drift-coder-7b-Q8_0.gguf`, 8,1 GB, SHA-256 `3f72be0316e3e78bd518fa824b4c0e4b5b431563e76b41be2fbb11afc86f6797`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros especializado en codigo. Sobre el checkpoint cuantizado a 4 bits `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit` se aplico un ajuste QLoRA de rango 16 durante 600 pasos con el dataset `Snaseem2026/iac-drift-pairs` (2.400 ejemplos sinteticos). Posteriormente se fusionaron los adaptadores, se convirtio con llama.cpp build b13368 y se cuantizo a Q8_0.

El autor indica que, sobre las 100 filas de test del dataset, las respuestas del GGUF Q8_0 son identicas byte a byte a las del modelo ajustado original. No se mencionan tecnicas adicionales como RLHF, DPO o decodificacion especulativa. El prompt de inferencia debe ser exactamente el que genera `build_messages` en `action/drift_core.py` del proyecto IaC Drift Guard, con temperatura 0; otros prompts no han sido probados.

## Capacidades

- Generacion de texto estructurado en JSON para triaje de drift: severidad, categoria, accion correctiva y ruta objetivo.
- Comparacion de estado declarado frente a estado observado de recursos de infraestructura.
- Cobertura practica de recursos de AWS en Terraform/OpenTofu; el dataset incluye dos escenarios de Kubernetes no probados en planes reales.
- Ejecucion en CPU mediante llama.cpp (`llama-server`), con soporte de plantilla Jinja (`--jinja`).
- Generacion de codigo y razonamiento heredados del modelo base Qwen2.5-Coder-7B-Instruct (no evaluados especificamente en esta ficha).
- Soporte de tool calling / function calling: no disponible como capacidad documentada del ajuste.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Triaje automatizado de drift en pipelines de Terraform/OpenTofu: tras un `terraform plan` o una comparacion con el estado real (por ejemplo via LocalStack o AWS), el modelo clasifica cada deriva y propone una accion correctiva en JSON, integrándose en un paso de CI que luego valida con OPA.
- Deteccion de derivas en tipos de recurso sin reglas especificas: el proyecto usa reglas para los tipos comunes y delega en este modelo el resto, que es precisamente donde aporta valor frente a enfoques basados solo en reglas.
- Auditoria de seguridad de configuracion: casos como cifrado de SQS desactivado se detectan y clasifican por severidad, lo que permite generar alertas o tickets automaticos.
- Revision de cambios en pull requests de infraestructura: el modelo puede analizar el diff declarado frente al observado y señalar la categoria y severidad del riesgo antes de aplicar el cambio.
- Ejecucion en entornos con recursos limitados: al caber en unos 9 GB de RAM y funcionar en CPU con llama.cpp, es viable en runners de GitHub o servidores sin GPU para tareas de triaje por lotes.
- Asistencia a equipos de plataforma en la priorizacion de derivas: al devolver severidad y categoria estructuradas, facilita ordenar la cola de remediacion y enrutar cada caso al equipo responsable segun la ruta objetivo.
- Prototipado de agentes de remediacion: el JSON de salida (accion y ruta) puede alimentar un paso posterior que genere el parche o la correccion, siempre con verificacion determinista.

## Benchmarks y rendimiento

Resultados publicados por el autor (conjuntos pequenos, no comparables con benchmarks estandar):

| Prueba | Resultado |
|---|---|
| 11 derivas en 10 tipos de recurso no vistos en entrenamiento (LocalStack, respuestas esperadas escritas de antemano) | Severidad y categoria correctas en las 11; 10 completamente correctas |
| 60 derivas capturadas de planes reales de Terraform (LocalStack y AWS) | 56 completamente correctas; las 60 pasaron la verificacion |
| Una deriva en un tipo no visto, en AWS real (cifrado de SQS desactivado) | Correcta |
| Primeras 100 filas del split de test del dataset | Accion, objetivo, severidad y categoria correctas en las 100 |

El propio autor advierte que la ultima fila dice poco: el split de test proviene de las mismas 16 plantillas que los datos de entrenamiento, y reglas simples tambien obtienen el 100 %. En tipos de recurso entrenados, las reglas igualaron al modelo y fueron mucho mas rapidas; el valor del modelo esta en los tipos que las reglas no cubren. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 9 GB de memoria libre para una ejecucion comoda con Q8_0; con menos memoria sigue funcionando leyendo el archivo desde disco.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU con llama.cpp. Cualquier GPU con al menos 10 GB de VRAM (por ejemplo RTX 3080/4080/4090) podria alojar el Q8_0 completo, aunque no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: si, en tarjetas con 10 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: `llama-server -m drift-coder-7b-Q8_0.gguf -c 4096 -np 1 --jinja --port 8080`; compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput: en un runner de GitHub con 2 vCPU y 7 GB de RAM, entre 2 y 3 minutos por recurso leyendo desde disco. No hay datos de latencia con memoria suficiente ni en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IaC Drift Guard (este) | 7,6 B | 4096 | Triaje de drift IaC (Terraform/OpenTofu, AWS) | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32768 (segun especificaciones del modelo base) | Codigo generalista | Apache-2.0 | Multiples formatos en Hugging Face |
| Reglas deterministas + OPA (enfoque del propio proyecto) | n/a | n/a | Deteccion por reglas | n/a | Integrado en IaC Drift Guard |

Frente al modelo base, este ajuste sacrifica generalidad a cambio de una salida JSON especializada y verificada en su tarea; frente a las reglas deterministas, es mas lento pero cubre tipos de recurso no contemplados. No se dispone de comparativas con otros modelos especializados en drift IaC en la informacion disponible.

## Limitaciones y advertencias

- `drift_cause` es una suposicion: el autor indica que acierta aproximadamente la mitad de las veces y que IaC Drift Guard lo descarta.
- Copia el diff de drift de forma imperfecta en estructuras anidadas; el diff debe calcularse en codigo.
- Con varios cambios en un mismo recurso, puede calificar el menos grave.
- En la practica solo cubre AWS; los dos escenarios de Kubernetes del dataset nunca se probaron en planes reales, y Azure y Google Cloud no estan probados.
- Solo ingles; no se ha evaluado en otros idiomas.
- El prompt debe ser exactamente el de `build_messages` con temperatura 0; otros prompts no estan probados y pueden producir salidas no fiables.
- La version Q4_K_M no se publica porque alteraba 91 de 101 respuestas; no hay alternativa mas ligera verificada.
- Sin las comprobaciones deterministas y OPA del proyecto, la salida debe tratarse como una sugerencia no verificada.
- Riesgo de alucinacion en campos no verificados (como la causa) y en la reproduccion del diff.
- Licencia Apache-2.0: permite uso comercial, pero es un modelo modificado del base y no esta afiliado a Qwen, HashiCorp, OpenTofu ni AWS.

## Enlaces

- Hugging Face: https://huggingface.co/praneshkumarc/iac-drift-guard-qwen2.5-coder-7b-gguf
- Repositorio GitHub del proyecto: `praneshkumarc/iac-drift-guard` (mencionado en la model card; no se proporciona URL completa)
- Dataset de entrenamiento: https://huggingface.co/datasets/Snaseem2026/iac-drift-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Checkpoint de partida del ajuste: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
