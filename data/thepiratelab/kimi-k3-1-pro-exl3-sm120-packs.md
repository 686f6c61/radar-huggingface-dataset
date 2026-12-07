# thepiratelab/Kimi-K3.1-Pro-EXL3-SM120-Packs

## Resumen

Kimi-K3.1-Pro-EXL3-SM120-Packs es un conjunto de pesos pre-cuantizados en formato EXL3 para servir el modelo `moonshotai/Kimi-K3.1-Pro` sobre hardware NVIDIA Blackwell de consumo profesional (RTX PRO 6000, arquitectura `sm_120`). Lo publica el usuario thepiratelab y no es un modelo entrenado desde cero, sino una redistribucion optimizada del modelo base de Moonshot AI, empaquetada especificamente para el stack de inferencia vLLM-Moet.

El repositorio contiene dos bloques: un paquete denso a 6 bits por peso (bpw) que cubre 628 lineales densos del transformer, y un paquete MoE (mezcla de expertos) con plan "M3d" que distribuye 92 capas de expertos en 8 rangos de tensor-parallel. El objetivo es hacer viable el despliegue de un modelo de gran tamano en un nodo de 8 GPU PCIe sin NVLink, algo que el modelo original en precision completa no permite.

La relevancia es practica: demuestra una receta reproducible (con imagen Docker, script de lanzamiento y prompt para agentes de codigo) para servir un modelo frontier en hardware de gama profesional. El repo pesa 729,5 GB y esta pensado para un entorno muy concreto: 8 GPU RTX PRO 6000 Blackwell, doble socket con AVX-512 y suficiente RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 92 capas MoE segun el empaquetado |
| Parametros totales | no disponible (el modelo base no detalla cifras en la informacion proporcionada) |
| Parametros activos | no disponible (top-64 expertos por token implicito en el empaquetado) |
| Longitud de contexto | 524K tokens mencionados en las pruebas de KV cache (no confirmado como maximo oficial) |
| Tipos de cuantizacion | EXL3 a 6 bpw (paquete denso) y EXL3 plan M3d (paquete MoE) |
| Idiomas soportados | no disponible |
| Licencia | `other`, nombre `kimi-k3.1-pro` (ver LICENSE del repo) |
| Formato de pesos | safetensors (shards EXL3 por rango) y packs `.exl3` con `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE). El empaquetado de thepiratelab no modifica la arquitectura: reorganiza los pesos en dos artefactos. El primero, `k31-exl3-6bpw`, contiene 18 ficheros con shards TP8 (`rank0..7.safetensors`, sus metadatos y un `replicated.safetensors`) que cubren 628 lineales densos, pasando de 13,41 GiB a 5,27 GiB por GPU. El segundo, `k31-exl3-moe-m3d_573`, contiene 745 ficheros con 736 packs `.exl3` distribuidos en 92 capas MoE por 8 rangos de tensor-parallel, cargando hasta 58,5 GB (`EXL3_MOE_MAX_GB`) y unos 405,7 expertos residentes por capa.

La innovacion tecnica no esta en el entrenamiento sino en el despliegue: cuantizacion EXL3 a 6 bpw para los lineales densos, un plan de reparto MoE (M3d) que permite cargar el 100% de los expertos top-64 en K=4 y K=3, y un drafter especulativo GQA (`Inferact/Kimi-K3.1-Pro-DSpark`) para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Kimi-K3.1-Pro.
- Generacion de codigo: las pruebas reportadas incluyen 60,6 tok/s en tarea de codigo y validacion exacta de 615/615 salidas en un test tipo Dijkstra.
- Razonamiento matematico: 61,4 tok/s en tarea de matematicas segun los resultados publicados.
- Salida estructurada tipo JSON para agentes: 397/397 salidas JSON validas en la prueba reportada.
- Decodificacion especulativa mediante drafter GQA opcional (`EXL3_SKIP_DRAFT=1` para desactivarlo).
- Soporte de contexto largo: 1,45M de tokens de KV en GPU y factor 2,76x a 524K segun las cifras del autor.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de codigo en produccion: el paquete denso a 6 bpw y el plan MoE permiten servir el modelo en 8 GPU RTX PRO 6000 con el stack vLLM-Moet, integrándolo en pipelines de revision o autocompletado donde se necesita baja latencia por token (60,6 tok/s reportados en codigo).
- Razonamiento matematico asistido: con 61,4 tok/s en tareas de matematicas y validacion exacta en pruebas de algoritmos, es adecuado para entornos de resolucion de problemas paso a paso con verificacion posterior.
- Agentes autonomos con salida JSON: la validacion 397/397 en JSON estructurado lo hace apto para orquestacion de agentes que requieren respuestas parseables y encadenamiento multi-paso.
- Procesamiento de documentos largos: el contexto de 524K tokens y la cache KV de 1,45M permiten analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue on-premise en hardware profesional: la receta con imagen Docker (`ghcr.io/kacper-daftcode/vllm-moet:k31-hybrid-r18`) y el script `run-k31-hybrid-r13.sh` facilitan montar el servicio en un nodo de 8 GPU sin depender de la nube.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para estudiar EXL3, planes MoE y decodificacion especulativa sobre arquitecturas Blackwell.
- Prototipado con agentes de codigo: el prompt incluido permite que herramientas como Cursor o Claude Code automaticen el despliegue completo, util para equipos que quieren validar el modelo rapidamente.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la model card, medidos sobre 8 GPU RTX PRO 6000 Blackwell (r18):

| Metrica | Resultado |
|---|---|
| Codigo (tok/s) | 60,6 |
| Matematicas (tok/s) | 61,4 |
| Verbatim C=1 (tok/s) | 69,3 |
| C=2 (tok/s) | 67,6 |
| C=8 dec_agg (tok/s) | 89,8 (80,1 wall) |
| KV en GPU | 1,45M tokens (2,76x a 524K) |
| Deriva de perplejidad (OOC) | +0,019% |
| Cambios de decodificacion hc90 | 0/896 |
| Dijkstra exacto | 615/615 |
| JSON de agente exacto | 397/397 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete denso ocupa 5,27 GiB por GPU; el paquete MoE se carga hasta 58,5 GB (`EXL3_MOE_MAX_GB`), por lo que se requiere un nodo con 8 GPU de gran capacidad.
- GPU objetivo: 8x NVIDIA RTX PRO 6000 Blackwell (`sm_120`, PCIe). No esta pensado para A100, H100 ni RTX 4090.
- No cabe en una unica GPU de consumo; requiere el nodo de 8 GPU con interconexion PCIe (P2P y ACS desactivado, RO=0 en Genoa xGMI).
- Software: vLLM-Moet (fork `kacper-daftcode/vLLM-Moet`), imagen Docker `ghcr.io/kacper-daftcode/vllm-moet:k31-hybrid-r18`, script `docker/sm120/run-k31-hybrid-r13.sh`.
- CPU y RAM: doble socket con AVX-512 y RAM suficiente (requisito indicado en la receta).
- Throughput reportado: 60,6-69,3 tok/s en decodificacion individual segun tarea; 89,8 tok/s agregados con concurrencia 8.
- Alternativas de despliegue: la receta esta atada a vLLM-Moet; no se mencionan llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro (base) | no disponible | no disponible | kimi-k3.1-pro | Hugging Face (moonshotai) |
| Kimi-K3.1-Pro-EXL3-SM120-Packs | no disponible | 524K (probado) | kimi-k3.1-pro | Hugging Face (thepiratelab) |
| Kimi-K3.1-Pro-DSpark (drafter) | no disponible | no disponible | no disponible | Hugging Face (Inferact) |

No se dispone de datos para comparar con modelos de la misma categoria (mismo tamano o misma tarea). La comparativa se limita a las variantes del propio modelo base y su drafter.

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribucion cuantizada del modelo base; sus sesgos y limitaciones son los de `moonshotai/Kimi-K3.1-Pro`, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los benchmarks del autor miden rendimiento, no fidelidad factual.
- Hardware muy especifico: solo funciona en el stack vLLM-Moet con GPU Blackwell `sm_120`; no es portable a otras GPU ni a frameworks estandar.
- Tamano del repo: 729,5 GB, lo que exige almacenamiento considerable y descarga prolongada.
- Licencia `other` (kimi-k3.1-pro): es necesario revisar el fichero LICENSE antes de cualquier uso comercial; no se detallan restricciones en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad sobre la calidad del empaquetado.
- Las cifras de rendimiento las publica el propio autor; no han sido verificadas de forma independiente.
- El drafter GQA requiere `EXL3_SKIP_DRAFT=1` para desactivarse, un detalle de configuracion que puede provocar errores si se omite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thepiratelab/Kimi-K3.1-Pro-EXL3-SM120-Packs
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Receta y prompt de agente: https://thepiratelab.com/recipes/kimi-k31-hybrid-8xpro6000
- Stack de serving (vLLM-Moet): https://github.com/kacper-daftcode/vLLM-Moet
- Receta en el repositorio: `recipes/kimi-k31-hybrid-8xpro6000.md`
- Imagen Docker: `ghcr.io/kacper-daftcode/vllm-moet:k31-hybrid-r18`
