# prabanta-dev/Qwen3-Coder-30B-A3B-Instruct-JNS

## Resumen

Qwen3-Coder-30B-A3B-Instruct-JNS es una conversion de formato del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Cloud (equipo Qwen) al formato JNS, propietario del motor de inferencia Janas-LLM escrito en C. El modelo original es un transformer de tipo mixture of experts (MoE) con 30 mil millones de parametros totales y 3 mil millones activos por token, especializado en generacion y edicion de codigo, con capacidad de rellenado en el medio (fill-in-the-middle) mediante etiquetas FIM.

La relevancia de esta ficha concreta reside en el formato y no en el modelo: los pesos se han reescrito para que Janas-LLM los lea desde disco de forma selectiva por experto, lo que permite ejecutar un MoE de 30B en equipos de consumo sin GPU. El autor documenta su uso en un portatil con Intel Core Ultra 9 185H y 32 GB de RAM, completando codigo en el cursor en VSCodium y operando como agente sobre un proyecto Gambas3.

No se ha reentrenado ni podado nada: el punto de partida es la cuantizacion Q4_K_M publicada por Unsloth AI en GGUF, reescrita por la herramienta `gguf2jns` del proyecto Janas conservando los metadatos. El resultado es un unico fichero de 18,56 GB que solo puede leer Janas-LLM, no llama.cpp ni otras herramientas compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (hereda del Qwen3-Coder-30B-A3B-Instruct original) |
| Parametros totales | 30 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3 mil millones por token |
| Longitud de contexto | 32 768 tokens en el ejemplo de arranque del servidor (`--ctx 32768`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); derivado de GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 30B parametros totales y 3B activos por token, entrenado por el equipo Qwen de Alibaba Cloud con soporte explicito de rellenado en el medio mediante los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`. Esa capacidad FIM es la que permite usarlo tanto para completado en el cursor como para chat, edicion y flujo agentico. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta publicacion concreta no introduce cambios en los pesos: parte del GGUF Q4_K_M de Unsloth AI y lo reescribe con `gguf2jns` en el orden de lectura de Janas-LLM, preservando metadatos. La innovacion esta en el layout del fichero: cada par (capa, experto) ocupa una ranura propia, de modo que el motor puede leer del disco solo los expertos que un token necesita, lo que hace viable el MoE en CPU y con memoria limitada. El motor Janas-LLM esta bajo GPL-3.0-or-later, licencia que no se aplica a los ficheros de pesos.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del modelo base Qwen3-Coder.
- Completado en el cursor (fill-in-the-middle) mediante las etiquetas FIM del modelo.
- Chat conversacional multi-turno y edicion de codigo guiada por instrucciones.
- Uso como agente: el autor documenta la lectura de un proyecto Gambas3 pequeno y la escritura de uno nuevo en su estilo, en 9 peticiones con el agente de linea de comandos de Continue y en 25 con Claude Code.
- Integracion con editores mediante llama.vscode y Continue en VSCodium.
- Capacidad de razonamiento y tool calling del modelo base: no confirmada en la informacion proporcionada para esta conversion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Completado de codigo en el editor: el modelo rellena huecos en el cursor gracias al entrenamiento FIM, y Janas-LLM lo sirve en local exponiendo un endpoint compatible con el puerto 11434, que llama.vscode y Continue consumen directamente.
- Refactorizacion y edicion agentica de proyectos pequenos: con 32k tokens de contexto puede leer varios ficheros de un proyecto y reescribirlos en su estilo, como demuestra el caso Gambas3 del autor.
- Desarrollo en portatiles sin GPU dedicada: al leer solo los expertos activos desde disco, un equipo con 32 GB de RAM y un Intel Core Ultra 9 185H puede ejecutar el modelo entero, lo que cubre escenarios de trabajo en movilidad o entornos sin acelerador.
- Asistente de codigo en entornos con requisitos de privacidad: al ejecutarse completamente en local, el codigo no sale de la maquina, lo que encaja en empresas con restricciones para enviar fuentes a servicios en la nube.
- Generacion de tests y documentacion a partir de codigo existente: el modo chat con contexto de 32k permite pasar modulos completos y pedir baterias de pruebas o docstrings.
- Prototipado rapido de scripts y utilidades de linea de comandos: la latencia en CPU es mayor que en GPU, pero suficiente para generacion interactiva de fragmentos cortos.
- Integracion en pipelines de CI para revision de estilo: el servidor local con API HTTP permite lanzar comprobaciones automatizadas sobre diffs sin depender de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero pesa 18,56 GB y en el ejemplo del autor cabe entero en un equipo de 32 GB de memoria; no requiere GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; el motor esta disenado para funcionar con o sin GPU, pero no se detallan modelos soportados.
- GPU de consumo: el caso documentado usa exclusivamente CPU (Intel Core Ultra 9 185H) con 32 GB de RAM.
- Despliegue: exclusivamente mediante Janas-LLM (`janas-server`), disponible para Linux x86-64 (Ubuntu 22.04, Debian 12 y posteriores). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato JNS es propietario del motor.
- Instalacion: descarga del binario desde las releases de GitHub y del modelo con `./janas-get qwen3-coder-30b-a3b`; arranque con `./janas-server <ruta>.jns --port 11434 --name qwen3-coder --ctx 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que completa codigo en el cursor de forma utilizable en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-JNS (esta ficha) | 30B | 3B | 32 768 (configurado) | JNS | Apache 2.0 | Si, via Janas-LLM |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B | 3B | no disponible | safetensors | Apache 2.0 | No practico sin cuantizar |
| Qwen3-Coder-30B-A3B-Instruct-GGUF (Unsloth) | 30B | 3B | no disponible | GGUF | Apache 2.0 | Si, via llama.cpp y derivados |

La diferencia frente a las otras dos entradas no esta en capacidad sino en el ecosistema de ejecucion: el original exige acelerador para un uso practico y el GGUF de Unsloth funciona con llama.cpp, mientras que esta conversion queda atada al motor Janas-LLM. No se dispone de datos de rendimiento comparativo entre ambos formatos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato cerrado: los pesos solo los lee Janas-LLM; no se pueden cargar en llama.cpp, Ollama, vLLM ni transformers, lo que limita la portabilidad y ata el uso a un proyecto mantenido por un unico autor.
- Plataforma: el binario solo se distribuye para Linux x86-64 (Ubuntu 22.04, Debian 12 y posteriores); no hay builds para macOS, Windows ni ARM en la informacion proporcionada.
- Cuantizacion unica: solo existe Q4_K_M, con la perdida de calidad asociada frente a pesos completos; no se ofrecen variantes de mayor o menor precision.
- Riesgo de alucinacion: inherente al modelo base, agravado en tareas de codigo cuando se piden APIs o funciones que no existen; conviene validar la salida con compilador y tests.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo Qwen3-Coder original.
- Idiomas: no se especifica la cobertura linguistica de esta conversion; el modelo base esta orientado a codigo, con soporte de lenguaje natural no detallado.
- Contexto: el ejemplo de despliegue fija 32 768 tokens, inferior al contexto nativo del modelo base si este fuese mayor; valores superiores no estan validados en la informacion disponible.
- Madurez: el repositorio registra cero descargas y un like en el momento de la consulta, y el proyecto Janas es reciente (soporte de este modelo por nombre desde la version v2026.11.10); no hay evidencia de uso en produccion a escala.
- Licencia: Apache 2.0 permite uso comercial, pero la del motor (GPL-3.0-or-later) es independiente y afecta a quien redistribuya o modifique Janas-LLM, no a los pesos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/prabanta-dev/Qwen3-Coder-30B-A3B-Instruct-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- GGUF de origen (Unsloth AI): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Documentacion de integracion con editores: https://github.com/prabanta-dev/janas/blob/main/docs/editor.md
- Documentacion de completado de codigo: https://github.com/prabanta-dev/janas/blob/main/docs/code-completion.md
