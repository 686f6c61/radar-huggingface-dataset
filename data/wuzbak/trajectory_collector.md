# Wuzbak/trajectory_collector

## Resumen

`Wuzbak/trajectory_collector` no es un modelo de lenguaje con pesos entrenados, sino la definicion en texto de un agente del ecosistema AxiomZero. El autor lo describe explicitamente como "an agent's definition, not trained weights": el artefacto versionado es la carta (charter) que define el comportamiento del agente, no un conjunto de parametros. La funcion declarada del agente es registrar tuplas verificadas de prompt, traza y recompensa para entrenamiento posterior, cada una ligada al recibo que la verifico, sin promover nada.

El repositorio contiene unicamente dos ficheros: `agent.jsonc`, con la definicion literal extraida del codigo que ejecuta el agente, y `MANIFEST.json`, con su hash SHA-256 para poder demostrar que la copia publicada coincide con la que se ejecuto. La libreria asociada es `axiomzero-agent` y los tags incluyen `axiomzero`, `agent` y `braid`.

Su relevancia es limitada para quien busque un modelo evaluable: no hay arquitectura, parametros, contexto ni benchmarks publicados. Resulta relevante unicamente como pieza de infraestructura de trazabilidad y recoleccion de datos dentro del proyecto AxiomZero, y como ejemplo de una practica de versionado de agentes basada en definiciones textuales en lugar de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una definicion de agente en texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `other` en metadatos) |
| Formato de pesos | no aplica; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento que describir. El artefacto es una definicion declarativa de agente escrita en JSONC (`agent.jsonc`), acompanada de un manifiesto con el SHA-256 de esa definicion. El autor indica que la definicion se copia literalmente ("verbatim") desde la fuente que ejecuta el agente, de modo que el repositorio actua como registro de versiones de la carta del agente.

La innovacion tecnica declarada no esta en el modelo sino en el mecanismo de verificacion: cada tupla registrada (prompt, traza, recompensa) queda vinculada al recibo que la verifico, y el agente no promueve nada por si mismo. No se proporcionan datos sobre volumen de tuplas, esquema de recompensa, formato de los recibos ni sobre el modelo que genera las trazas.

## Capacidades

- Registro de tuplas verificadas de prompt, traza y recompensa para entrenamiento posterior.
- Vinculacion de cada tupla al recibo de verificacion correspondiente.
- Versionado de la propia definicion del agente mediante `agent.jsonc` y su hash SHA-256 en `MANIFEST.json`.
- No se declara capacidad de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes multi-paso mas alla de la recoleccion de trazas.
- No se declaran capacidades multilingues.
- No se declara ningun modo especial (thinking, vision, audio).

## Casos de uso

- Recoleccion de datos para ajuste fino: el agente registra pares de prompt y traza junto con una recompensa, lo que permite construir un dataset de preferencias o de refuerzo sin anadir logica de entrenamiento al bucle de ejecucion.
- Auditoria de trazas de agentes: al ligar cada tupla a su recibo de verificacion, un equipo puede reconstruir que ejecucion produjo cada ejemplo y comprobar su integridad antes de incorporarlo a un pipeline de entrenamiento.
- Control de procedencia de datasets: el `MANIFEST.json` con el SHA-256 permite demostrar que la definicion del agente publicada coincide con la que genero las trazas, requisito habitual en revisiones de reproducibilidad.
- Versionado de comportamiento de agentes: equipos que cambian prompts o politicas de un agente pueden mantener un historial de cartas en repositorios separados, con trazabilidad de que version produjo cada lote de datos.
- Separacion entre recoleccion y promocion: el agente no promueve nada, de modo que encaja en arquitecturas donde un revisor humano o un job independiente decide que tuplas pasan al conjunto de entrenamiento.
- Integracion en el ecosistema AxiomZero: el repositorio se enlaza con el sitio del proyecto y con su espacio gemelo en Hugging Face Spaces, por lo que sirve como pieza de referencia para quien despliegue agentes de esa plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible; el artefacto es texto y no requiere acelerador.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El unico consumo previsto es la lectura de `agent.jsonc` por parte del runtime `axiomzero-agent`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (definiciones de agente versionadas como texto en lugar de pesos).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede evaluarse con benchmarks estandar.
- La informacion publicada es minima (dos ficheros y una descripcion de una frase); no hay documentacion del esquema de tuplas, del formato de recibos ni del runtime.
- La licencia `defensive-public-commons` esta etiquetada como `other` en los metadatos de Hugging Face; no se detallan en la informacion disponible los terminos exactos ni las restricciones para uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en el mismo instante, lo que indica ausencia de validacion por parte de la comunidad.
- No se declaran idiomas soportados ni sesgos conocidos; al no haber modelo, no aplican en el sentido habitual, pero tampoco hay garantias sobre el contenido de las trazas que el agente pueda registrar.
- Riesgo de alucinacion: no aplica al artefacto en si, pero no se documenta que modelo produce las trazas ni como se valida su calidad.
- No se especifica el significado de la referencia "Slot Z74[72]" ni del termino "braid" incluido en los tags.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/trajectory_collector
- Sitio del proyecto: https://axiomzerospc.org
- Espacio gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
