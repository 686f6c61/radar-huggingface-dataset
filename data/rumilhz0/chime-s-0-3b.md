# Rumilhz0/Chime-S-0.3B

## Resumen

Chime-S-0.3B es un modelo de clasificacion de texto y enrutado ligero, parte de la serie Chime (Chime-G y Chime-S) desarrollada por Rumilhz0, pensado como compuerta de memoria local y enrutador espinal ("spinal router") para el sistema Chimera Memory. Se presenta como un filtro L0 de pre-seleccion que decide, en tiempo real, si un turno de conversacion debe omitirse (chitchat) o dirigirse a un dominio concreto, ademas de estimar el ambito de memoria cruzado.

Tecnicamente es un derivado fine-tuneado de qihoo360/Zhinao-ChineseModernBert, con arquitectura ModernBERT y 227.018.496 parametros (0,3B nominales), distribuido en safetensors BF16 bajo licencia Apache 2.0. Su relevancia radica en que funciona en tiempo real sobre CPU pura (64-110 ms por turno con unos 1 GB de RAM), lo que permite desplegar enrutado de memoria en portatiles sin GPU dedicada, con latencias de unos 35 ms en GPU.

El modelo es multi-cabecera: combina una compuerta de omision de chitchat, un prior suave de 7 dominios y un estimador de ambito cruzado, orientado a pipelines de agentes con memoria a largo plazo en chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer denso, fine-tune de Zhinao-ChineseModernBert) |
| Parametros totales | 227.018.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors; soporte opcional de 4-bit NF4 via bitsandbytes en GPUs de 6-8 GB |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer con atencion y capas optimizadas para secuencias eficientes, heredado de qihoo360/Zhinao-ChineseModernBert (Apache 2.0) mediante fine-tuning. La salida no es una unica clase, sino un conjunto de cabeceras: una compuerta de omision de chitchat (skip-gate), un prior suave de 7 dominios y un estimador de ambito cruzado para gestion de memoria entre sesiones o contextos.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; el autor declara que se distribuye con pesos safetensors limpios y sin datos propietarios ni logs privados. El modelo se publica como parte del ecosistema Chimera Memory junto con el modelo hermano Chime-G-0.6B, formando una pareja de enrutado y generacion.

## Capacidades

- Clasificacion de texto multi-cabecera orientada a enrutado de memoria.
- Compuerta de omision de chitchat: decide si un turno debe descartarse en el filtro L0.
- Prior suave sobre 7 dominios para dirigir el turno al ambito de memoria adecuado.
- Estimacion de ambito cruzado (cross-scope) para gestionar memoria entre dominios.
- Funcionamiento como reranker y router espinal para pipelines de agentes.
- Soporte bilingue chino-ingles.
- Ejecucion en tiempo real en CPU pura (64-110 ms/turno, ~1 GB RAM) y en GPU (~35 ms).
- No dispone de generacion de texto, razonamiento abierto, codigo, matematicas ni vision.

## Casos de uso

- Filtrado de chitchat en asistentes conversacionales: el modelo actua como compuerta L0 que descarta turnos triviales antes de invocar modelos mayores, reduciendo coste y latencia con una tasa de falsos descartes medida del 0,00% en el benchmark ciego.
- Enrutado de memoria en agentes con contexto largo: el prior de 7 dominios decide a que almacen o indice de memoria debe ir cada turno, evitando contaminacion entre temas (bleed medido del 2,03%).
- Despliegue en portatiles y entornos sin GPU: al correr en CPU pura a 64-110 ms por turno, es adecuado para asistentes locales y aplicaciones de escritorio.
- Pre-filtrado previo a un LLM generativo: insertado delante de Chime-G-0.6B o de otro modelo grande, recorta el numero de llamadas al modelo generador.
- Gestion de memoria multi-sesion en agentes: el estimador de ambito cruzado permite decidir si un recuerdo debe reutilizarse en otro contexto o sesion.
- Reranking de candidatos de memoria: la salida de clasificacion se emplea para reordenar recuperaciones de un sistema RAG o de memoria episodica.
- Monitorizacion y analitica de conversaciones: clasificacion de dominios en lotes en chino e ingles para etiquetar historiales.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark ciego del autor:

| Metrica | Valor |
|---|---|
| Skip AUC | 0,9937 |
| False-Skip Rate | 0,00% |
| SkipRec | 87,5% |
| 7-Domain Macro-AUC | 0,9234 |
| Bleed | 2,03% |
| Latencia GPU | ~35 ms |
| Latencia CPU (Ryzen 7 5800H, 8C/16T) | 64-110 ms por turno |
| Memoria | 0,45 GB en GPU BF16; ~1,0 GB RAM en CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,45 GB en BF16 en GPU; opcion de 4-bit NF4 para GPUs de 6-8 GB mediante bitsandbytes (>=0,45.0).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; no requiere A100, H100 ni RTX 4090.
- CPU: funciona en tiempo real en CPU pura (~1 GB de RAM); medido sobre AMD Ryzen 7 5800H (8C/16T).
- Cabe en cualquier GPU de consumo, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: servidor propio `chime-server` del repositorio chime-models (`chime-server --model Rumilhz0/Chime-G-0.6B --spinal-model Rumilhz0/Chime-S-0.3B --port 18474`); otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: ~35 ms/turno en GPU y 64-110 ms/turno en CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime-S-0.3B | 227 M | no disponible | Clasificacion / enrutado de memoria | Apache 2.0 | Hugging Face (Rumilhz0/Chime-S-0.3B) |
| Chime-G-0.6B | no disponible | no disponible | Modelo hermano de la serie Chime | Apache 2.0 | Hugging Face (Rumilhz0/Chime-G-0.6B) |
| qihoo360/Zhinao-ChineseModernBert | no disponible | no disponible | Encoder base chino | Apache 2.0 | Hugging Face (qihoo360) |

No se dispone de resultados comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificacion y enrutado: no genera texto ni resuelve tareas abiertas; usarlo fuera de ese proposito no es adecuado.
- Cobertura linguistica limitada a chino e ingles.
- Longitud de contexto no documentada en la model card; debe verificarse antes de usarlo con turnos muy largos.
- Riesgo de alucinacion bajo en su tarea (clasificacion), pero las decisiones de enrutado pueden ser incorrectas en dominios no representados en el entrenamiento.
- Los benchmarks publicados son autoinformados por el autor en un benchmark ciego propio, sin evaluacion independiente.
- Derivado comunitario no afiliado ni respaldado por Qihoo 360 Zhinao Team.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- Descargas registradas: 0; 1 like en el momento de la consulta, lo que indica adopcion practicamente nula y menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Rumilhz0/Chime-S-0.3B
- Repositorio chime-models: https://github.com/rumilhz/chime-models
- Repositorio Chimera Memory: https://github.com/rumilhz/chimera-memory
- Coleccion Chime Series: https://huggingface.co/collections/Rumilhz0/chime-series-chime-g-and-chime-s-6b3726754f7d48cd927f26da
- Modelo base: https://huggingface.co/qihoo360/Zhinao-ChineseModernBert
