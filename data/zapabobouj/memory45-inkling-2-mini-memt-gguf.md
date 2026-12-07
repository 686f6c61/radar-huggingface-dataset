# zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF

## Resumen

Memory45-Inkling-2-Mini-MemT-GGUF es un adaptador de memoria episodica publicado por el usuario zapabobouj sobre el modelo base Inkling-2-Mini (variante Unbound-Uncensored v3.1, cuantizacion IQ3_S). No se trata de un modelo de lenguaje completo, sino de un parche LoRA de rango 14 sobre la capa de salida que inyecta dos registros ficticios ("codigos de recogida") asociados a los nombres Velmora y Neriton. El repositorio distribuye tres artefactos: una edicion estandar compatible con `--lora` de llama.cpp (5.693.920 bytes), una plantilla de chat bilingue en ingles y japones (12.720 bytes) y una edicion experimental MemT de 48.768 bytes que requiere un lector y un puente nativo propios.

El interes tecnico del proyecto no reside en sus capacidades generativas, sino en el mecanismo: demuestra como un adaptador de muy pocos parametros puede condicionar respuestas exactas sobre hechos sinteticos sin incluirlos en el prompt. La model card reporta verificacion byte a byte con hashes SHA-256 y una evaluacion de 60 respuestas en la que la edicion nativa sin plantilla obtuvo 16/27 respuestas exactas o "desconocido" y filtro codigos completos en 2 de 33 respuestas no relacionadas.

La relevancia es acotada: es una prueba de concepto reproducible para estudiar inyeccion de memoria en modelos abiertos, no un modelo listo para produccion. El autor lo restringe explicitamente a registros sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 14 sobre capa de salida (adaptador), modelo base transformer Inkling-2-Mini |
| Parametros totales | 34.406 (dato safetensors del repo; corresponde al adaptador, no al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Inkling-2-Mini v3.1) |
| Tipos de cuantizacion | IQ3_S en el modelo base; adaptador LoRA en GGUF (sin cuantizacion adicional documentada) |
| Idiomas soportados | en, ja |
| Licencia | no disponible (el repo incluye `LICENSE-inkling-template.txt` para la plantilla heredada) |
| Formato de pesos | GGUF (adaptador LoRA y MemT), plantilla Jinja |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 14 aplicado a la capa de salida del modelo base Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO, cuantizado en IQ3_S. La edicion estandar almacena los valores corregidos en esos pesos LoRA y se carga con el conmutador `--lora` de llama.cpp, requiriendo una build con soporte de "activated LoRA" (revision probada `33aeb17f85869279e3821f746bc645357139bc2c`). La plantilla bilingue `chat.jinja` mapea peticiones de codigo de recogida y un unico nombre registrado a la pregunta canonica, contiene alias pero no los codigos, y elimina intercambios privados previos del prompt.

La edicion MemT usa el tipo de adaptador `memory45_memt_v1` y una arquitectura distinta: el lector combina las probabilidades de caracter recuperadas de una matriz de memoria especifica de la conversacion con las probabilidades del siguiente token del modelo. El prompt solo contiene la pregunta y un campo de memoria vacio; ni el texto del registro ni el codigo se inyectan como texto. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Recuperacion de dos hechos sinteticos: codigo de recogida de Velmora (`N6W-253`) y de Neriton (`T4K-907`).
- Condicionamiento de respuestas via LoRA activado por la formulacion inicial de la pregunta.
- Soporte bilingue limitado a ingles y japones mediante plantilla de chat dedicada.
- Modo de razonamiento desactivable (`reasoning_effort: none`, `--reasoning off`).
- Integracion con llama.cpp via `llama-server` y API compatible con `/v1/chat/completions`.
- Edicion MemT con lectura/escritura de matriz de memoria conversacional mediante puente nativo.
- No se documentan capacidades de codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Investigacion de inyeccion de memoria en LLM: el par LoRA + plantilla permite estudiar como un adaptador de ~5,7 MB condiciona respuestas factuales sin incluirlas en el prompt, con hashes reproducibles.
- Pruebas de regresion de runtimes llama.cpp: los dos pares pregunta/respuesta y los hashes SHA-256 sirven como test deterministico para validar builds con soporte de activated LoRA.
- Evaluacion de filtrado de informacion privada: la metrica de 2/33 fugas de codigo en respuestas no relacionadas es un caso de estudio sobre contencion de secretos en adaptadores.
- Prototipado de asistentes con "ledger" sintetico: util para disenar flujos de atencion al cliente con codigos de referencia ficticios antes de conectar datos reales.
- Docencia sobre LoRA y plantillas Jinja: el repositorio incluye plantilla comentada, hashes y comandos de verificacion paso a paso.
- Prueba de concepto de memoria episodica externa: la edicion MemT demuestra un pipeline lector + puente + backends separado del prompt, replicable en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Resultado (edicion nativa sin plantilla) |
|---|---|
| Respuestas exactas o "desconocido" sobre memoria | 16/27 |
| Respuestas no relacionadas con codigo completo filtrado | 2/33 |
| Respuestas con fragmentos de tres caracteres | 2/33 |
| Respuestas medidas en total | 60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador estandar ocupa 5.693.920 bytes (~5,4 MiB); la edicion MemT, 48.768 bytes. El coste de VRAM lo determina el modelo base Inkling-2-Mini IQ3_S, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. Al ser un base cuantizado IQ3_S, es probable que quepa en GPU de consumo, pero no se confirma.
- Despliegue: llama.cpp (`llama-server`) con build que soporte activated LoRA; la edicion MemT requiere ademas el lector `memory45_memt_cli.py`, el puente nativo (`memory45_memt_bridge.dll`) y los backends de llama.cpp.
- Latencia y throughput: no disponibles. El autor ejecuto verificacion en CPU con `-np 1 --no-cache-prompt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Memory45-Inkling-2-Mini-MemT | 34.406 (adaptador) | no disponible | LoRA / adaptador de memoria | no disponible | Hugging Face, 168 descargas |
| Inkling-2-Mini-Unbound-Uncensored v3.1 (base) | no disponible | no disponible | LLM cuantizado IQ3_S | no disponible | Hugging Face (Abiray) |
| Adaptadores LoRA convencionales | variable | depende del base | LoRA de tarea | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Disenado exclusivamente para registros sinteticos; el autor advierte que la edicion nativa tiene fallos de aceptacion pendientes.
- Fuga residual de informacion: 2 de 33 respuestas no relacionadas contenian el codigo completo y 2 de 33 fragmentos de tres caracteres.
- Solo ingles y japones; sin soporte documentado de otros idiomas.
- Dependencia de una build concreta de llama.cpp (revision `33aeb17f...`) con activated LoRA; otras versiones pueden no reproducir el comportamiento.
- La activacion depende de la formulacion exacta de la pregunta o de la plantilla; el acceso directo a tokens crudos omite la plantilla y rompe el enrutado.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribucion.
- El dato de 34.406 parametros corresponde al adaptador, no al modelo base; no debe interpretarse como tamano del LLM.
- Riesgo de alucinacion sobre hechos fuera de los dos registros almacenados; no se documenta alineacion ni evaluaciones de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF
- Modelo base: https://huggingface.co/Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF
- Plantilla de chat original de Inkling: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/chat_template.jinja
- Resultados de evaluacion de la edicion nativa: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/a1ecec35f683119c15cb52645abf4e0c21233a6c/native-lora/evaluation.json
- LoRA estandar corregido: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/memory45-corrected.gguf
- Plantilla bilingue: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/chat.jinja
- Licencia de la plantilla heredada: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/LICENSE-inkling-template.txt
