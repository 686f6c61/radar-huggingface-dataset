# teal33t/periscope-mini-4b-gguf

## Resumen
Periscope-Mini 4B es un modelo de lenguaje especializado en triaje de filtraciones de ransomware, distribuido en formato GGUF y desarrollado por el usuario teal33t. Se trata de un ajuste LoRA de rango 32 (64,9 M de parámetros entrenados) sobre Qwen/Qwen3.5-4B, entrenado con Unsloth y PEFT, y pensado para leer publicaciones de sitios de filtraciones ("leak-site posts") y devolver una evaluacion estricta en JSON con la empresa afectada, su sector, pais, tipos de datos expuestos, severidad, resumen y evidencia citada.

El modelo resuelve un problema concreto de la respuesta a incidentes: extraer informacion estructurada y verificable de texto no estructurado sobre victimas de ransomware, con una regla clave de comportamiento, la abstencion explicita cuando la empresa no es identificable, en lugar de inventar datos. El repositorio combina el modelo fusionado y cuantizado a Q4_K_M (2,82 GB) para llama.cpp, el adaptador LoRA para PEFT y cuatro system prompts que definen las tareas.

Su relevancia actual radica en el enfoque: un modelo pequeno, ejecutable en CPU, con salida JSON estricta, verificacion de evidencia literal y abstención controlada, orientado a pipelines de ciberseguridad y automatizacion de triaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B con adaptador LoRA (rango 32) |
| Parametros totales | No disponible (el repo declara un tamaño de 3,1 GB y no verifica el recuento de parametros; el modelo base es de 4B) |
| Parametros activos | no disponible (no es MoE; el ajuste LoRA entrena 64,9 M de parametros) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en formato PEFT |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`periscope-mini-qwen35-4b-Q4_K_M.gguf`, 2,82 GB) y safetensors/LoRA (`lora/`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y le aplica un ajuste fino con LoRA de rango 32, lo que supone 64,9 M de parametros entrenados. El entrenamiento se realizo con Unsloth y PEFT. La version GGUF se obtiene fusionando el adaptador en los pesos base y cuantizando despues a Q4_K_M, de modo que el archivo resultante (2,82 GB) se ejecuta de forma autonoma en llama.cpp, incluso en CPU con `-ngl 0`.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card si indica que el modelo aplica plantilla de chat y una fase de razonamiento que puede desactivarse con `--reasoning off` o `enable_thinking: false` para obtener respuestas JSON planas. La arquitectura del modelo base Qwen3.5-4B (attention, posibles innovaciones internas) no se especifica en la informacion proporcionada.

## Capacidades
- Generacion de texto estructurado en JSON estricto, tipicamente con `response_format: json_object` y temperatura 0.
- Tareas especializadas de ciberseguridad definidas por cuatro system prompts:
  - `company_profile`: identifica la empresa victima (nombre canonico, clase industrial de 18 categorias, pais, homepage y perfil factual desde metadatos y arbol de ficheros).
  - `file_tree_triage`: clasifica tipos de datos, asigna sensibilidad (critical/high/medium/low) y senala los 3 activos mas sensibles sin inventar nombres de fichero.
  - `volume_audit`: compara volumen reclamado frente a observado y clasifica como `full_dump`, `partial_sample`, `volume_bluff` o `pressure_only`.
  - `abstention`: determina si la victima es identificable (`ABSENT`) o si el contenido no es un incidente (`NON_INCIDENT`, plantillas, folletos, muestras).
- Verificacion de evidencia: el campo `evidence_cited` debe copiar literalmente cadenas del texto de entrada.
- Capacidad de abstencion explicita cuando no hay empresa identificable, en lugar de alucinar.
- Compatible con clientes OpenAI-style (`/v1/chat/completions` en llama-server).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Triaje automatizado de publicaciones en sitios de filtraciones: el modelo procesa el texto del post y devuelve un JSON con empresa, sector, pais, severidad y evidencia, reduciendo el trabajo manual de analistas SOC en la fase inicial de incidentes.
- Clasificacion de volumen reclamado frente a observado: la tarea `volume_audit` permite etiquetar cada post como volcado completo, muestra parcial, bluff de volumen o presion, lo que ayuda a priorizar alertas en funcion de la credibilidad de la amenaza.
- Construccion de un feed estructurado de victimas: integracion en un pipeline que ingiere los posts y persiste los JSON validados en una base de datos para informes de tendencias (sectores, paises, tipos de datos) sin revision manual.
- Enriquecimiento de alertas CTI: el perfil factual generado (`company_profile`) puede alimentar un CRM o una ficha de cliente/ticket con datos basicos de la victima y su exposicion de datos (ERP, CAD/IP, RRHH, PII).
- Triage de arboles de ficheros filtrados: la tarea `file_tree_triage` prioriza los activos mas sensibles (por ejemplo, directorios `/hr/`, `/cad/`, `/erp/`) para que el equipo de respuesta determine donde centrar el analisis forense.
- Filtrado de falsos positivos y plantillas: la tarea `abstention` descarta posts de plantillas, folletos o muestras (`NON_INCIDENT`) y evita generar entradas falsas en el registro de incidentes.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de 2,82 GB ejecutable en CPU, permite procesar lotes de posts en servidores sin GPU dentro de la red interna del equipo de seguridad.

## Benchmarks y rendimiento
La model card publica un benchmark de 445 filas etiquetadas en las cuatro tareas. Una fila se considera aprobada solo si la respuesta es JSON valido, cumple el esquema campo a campo y cada cadena de evidencia aparece literalmente en la entrada.

| Metrica (445 filas) | Base Qwen4-35B-A3B | Periscope v1 (35B) | Periscope-Mini (4B) | Mini tras checks del cliente |
|---|---|---|---|---|
| Validez JSON estricta | 0,0% | 100,0% | No disponible (dato truncado en la model card) | No disponible (dato truncado) |

No se dispone en la informacion proporcionada del resto de filas de la tabla de benchmark ni de resultados de MMLU, HumanEval, GSM8K u otras metricas generales. No se deben asumir valores no publicados.

## Requisitos de hardware
- El GGUF Q4_K_M ocupa 2,82 GB, por lo que puede ejecutarse en CPU con `-ngl 0`. El repo completo ocupa 3,1 GB.
- VRAM estimada para inferencia con `--ctx-size 8192`: no disponible de forma explicita; por el tamaño del Q4_K_M (2,82 GB) mas la cache KV, cabe holgadamente en GPUs consumer con 4-8 GB de VRAM si se descargan capas a GPU quitando `-ngl 0`.
- GPU recomendadas: no disponibles en la informacion proporcionada; funcionan GPUs consumer de gama media habida cuenta del tamaño cuantizado.
- Opciones de despliegue: llama.cpp/llama-server (probado con build 13171), `--jinja` y `--reasoning off` para aplicar plantilla y omitir la fase de pensamiento. Tambien se puede usar el adaptador LoRA PEFT sobre el modelo base con frameworks que soporten LoRA (no se listan detalles de despliegue en la informacion).
- Latencia y throughput estimados: no disponibles.
- Nota: la model card advierte que el recuento de parametros no esta verificado y no debe inferirse tamaño de pesos o VRAM a partir de el.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia interna, el propio autor publica un modelo de 35B entrenado de la misma forma:

| Modelo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Periscope-Mini 4B | Qwen3.5-4B + LoRA rango 32 | GGUF Q4_K_M de 2,82 GB | Apache 2.0 | Hugging Face teal33t/periscope-mini-4b-gguf |
| Periscope v1 35B | Entrenado igual que Mini | no disponible | no disponible | Hugging Face teal33t/periscope-v1-qwen4-35b-lora |
| Base Qwen3.5-4B | — | 4B | no disponible | Hugging Face Qwen/Qwen3.5-4B |

No disponibles otros modelos comparables de la misma categoria especializada en triaje de filtraciones ransomware.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada; el modelo esta entrenado y evaluado en ingles y sobre un dominio muy concreto (posts de ransomware), por lo que su comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: los prompts exigen no inventar hechos y abstenerse cuando la empresa no es identificable, y el benchmark penaliza cualquier evidencia no presente literalmente en la entrada. Aun asi, la model card solo reporta validez JSON estricta en la tabla visible; no se muestran tasas de abstencion ni de errores de extraccion.
- Limitaciones de contexto o idioma: soporta solo ingles; la longitud de contexto maxima no esta documentada (el ejemplo usa 8192 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion; el modelo base Qwen3.5-4B tiene su propia licencia (no documentada en la informacion proporcionada), por lo que conviene revisar las condiciones del base model al distribuir derivados.
- Caveat de produccion: la cuantizacion Q4_K_M introduce perdida de precision respecto al modelo fusionado en precision completa; no se reportan metricas diferenciales entre cuantizaciones. La validez JSON estricta del modelo sin los checks del cliente no esta completa en la informacion visible.
- El repositorio indica que el recuento de parametros no esta verificado.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/teal33t/periscope-mini-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (codigo, cliente, verificador y harness de evaluacion): https://github.com/teal33t/periscope-mini
- Modelo 35B del mismo autor: https://huggingface.co/teal33t/periscope-v1-qwen4-35b-lora
