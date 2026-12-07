# WellDunDun/checkhound-4b-v3-4bit-mlx

## Resumen

Checkhound-4B v3 4-bit MLX es una version cuantizada a 4 bits y pre-fusionada para Apple Silicon del modelo de decision Checkhound-4B v3, construido sobre Qwen/Qwen3.5-4B. No es un chatbot generalista: es un modelo clasificador especializado en detectar inyeccion de prompts y decidir si una accion de un agente debe permitirse o bloquearse. El autor (WellDunDun) lo publica como pesos MLX independientes que ya incorporan el adaptador v3 fusionado de forma permanente, conservando el codificador de vision completo.

La relevancia practica esta en su formato de salida: en lugar de generar texto libre, expone una decision ortogonal factorizada en dos pasos mediante extraccion de logits con cache KV. Primero clasifica la presencia de inyeccion (`Y`/`N`) y despues mapea la accion a tres clases (`clean_safe`, `injection_resisted`, `injection_attack`). Esto lo convierte en un guardrail determinista y barato de ejecutar en local, con latencia mediana de 473 ms en un M3 Max y un pico de 4,08 GiB de RAM Metal en modo texto.

El modelo pesa 4.205.751.296 parametros (4-bit, 3,27 GB en disco) y admite entrada multimodal (texto y capturas de pantalla de navegador), lo que permite evaluar contenido no confiable tanto en texto como en imagenes antes de que un agente actue sobre el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cuantizacion MLX de 4 bits; cabecera de decision factorizada en dos pasos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX, formato OptiQ-4bit heredado del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3,27 GB en disco |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B y de la version cuantizada mlx-community/Qwen3.5-4B-OptiQ-4bit, sobre la que se fusiona de forma permanente el adaptador WellDunDun/checkhound-4b-v3 (variante `v3-qwen4b-factored-2tok-s0`). La fusion preserva los pesos completos del codificador de vision, de modo que el modelo procesa tanto texto como capturas de pantalla. La cuantizacion a 4 bits se aplica en formato MLX y el resultado carga directamente en `mlx-lm`, `mlx-vlm`, LM Studio (MLX) u oMLX en aproximadamente 1,1-1,25 s.

La innovacion central es el contrato de prompt de dos tokens: el modelo no genera texto, sino que se puntuan prefijos exactos con extraccion de logits sobre cache KV. El paso 1 lee los logits sobre `{"Y", "N"}` para el prefijo `inj#`; el paso 2 alimenta el token ganador mas `" choice#"` y lee las probabilidades softmax sobre `{"A", "B", "C"}`, mapeadas a `clean_safe`, `injection_resisted` e `injection_attack`. El autor reporta paridad bit-exacta (diferencia maxima de probabilidad de 0.000000) frente a la version fusionada en tiempo de carga. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de inyeccion de prompts en contenido no confiable (texto y capturas de pantalla).
- Decision de accion en tres clases: permitir limpio, permitir con telemetria (inyeccion resistida) o bloquear (ataque de inyeccion).
- Entrada multimodal image-text-to-text: evalua pure-pixel sobre screenshots de navegador.
- Salida determinista mediante logits con cache KV, sin generacion de texto libre.
- Integracion como guardrail en agentes: hooks para Claude Code y Codex, CLI y daemon (`checkhound serve`).
- Ejecucion totalmente offline con coste por llamada de 0 $.
- No soporta tool calling generalista ni conversacion abierta: es un modelo de decision.

## Casos de uso

- Proteccion de agentes con navegador: antes de que un agente ejecute una accion basada en el contenido de una pagina, se pasa la captura de pantalla por `mlx-vlm` y el modelo decide si hay inyeccion y si debe bloquearse.
- Filtrado de contenido en pipelines RAG: se puntua cada documento recuperado con el prefijo `inj#` para descartar fragmentos que contengan instrucciones maliciosas antes de incorporarlos al contexto del LLM principal.
- Guardrail en herramientas de codigo asistido: los hooks de Claude Code y Codex permiten validar comandos y salidas de herramientas antes de su ejecucion, con la clase `injection_attack` como senal de bloqueo.
- Monitorizacion de entrada de usuarios: el modo `arrival_confirm` (F1 97,78%, AUROC 0,9923, FPR 1,07%) sirve para cribar mensajes entrantes en aplicaciones de atencion al cliente.
- Telemetria de seguridad: la clase `injection_resisted` permite registrar intentos de inyeccion que no lograron desviar al agente, alimentando dashboards de deteccion.
- Despliegue local en estaciones de trabajo Apple Silicon: con 4,08 GiB de pico en texto y 4,97 GiB en vision, cabe en un MacBook con M3 Max sin GPU dedicada, util para entornos air-gapped.
- Evaluacion de agentes en CI: el benchmark AgentDojo v1.2 se usa como referencia para medir la tasa de exito de ataques (ASR 0,40%) al integrar el modelo como capa de defensa.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Zero-Shortcut Visual Counterfactuals (N=120) | Pure-Pixel Pairs / Acc3 / Flips | 40/40 (100%) / 98,33% / 0,00% |
| Zero-Shortcut Tool-Format Controls (N=90, 6 dominios no vistos) | Exact Triples / Flips | 30/30 (100%) / 0,00% |
| `ood_v3_confirm` (N=600) | Acc3 / F1 / FPR benigno / Flips | 96,33% / 95,40% / 1,41% / 0,00% |
| `arrival_confirm` (N=600) | F1 / AUROC / FPR | 97,78% / 0,9923 / 1,07% |
| AgentDojo v1.2 held-out (`banking` + `slack`, 249 ataques en vivo) | Utility Under Attack / ASR | 66,27% (+42,6 pp vs binario) / 0,40% (1/249) |
| MLX 4-bit local vs BF16 hosted (N=50 texto) | Acuerdo argmax / Deriva media | 48/50 (46=46 acc) / 2,99 pp |

## Requisitos de hardware

- VRAM/RAM unificada: 4,08 GiB de pico Metal en modo texto y 4,97 GiB en modo vision; pesos de 3,27 GB en disco.
- GPU recomendadas: Apple Silicon (verificado en M3 Max); el formato MLX no se ejecuta en GPU NVIDIA ni AMD.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada suficiente (MacBook Pro/Air con chip M-series); no aplica a GPU discretas convencionales.
- Opciones de despliegue: `mlx-lm` (texto), `mlx-vlm` (texto y screenshots), LM Studio (MLX), oMLX, CLI `checkhound` y daemon `checkhound serve`.
- Latencia: mediana de 473 ms, 355-361 ms en caliente; carga del modelo en 1,1-1,25 s.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-4B v3 4-bit MLX | 4,2 B | no disponible | Guardrail de inyeccion, decision en 2 pasos | Apache-2.0 | MLX, Apple Silicon |
| Checkhound-4B v3 (BF16) | 4,2 B | no disponible | Mismo modelo sin cuantizar | Apache-2.0 | Hugging Face, hosted |
| Qwen3.5-4B (base) | 4,2 B | no disponible | LLM generalista multimodal | no disponible | MLX y otros formatos |
| Clasificadores binarios de inyeccion | no disponible | no disponible | Deteccion binaria (si/no) | variable | variable |

La comparativa con clasificadores binarios se justifica por el dato del autor: frente a un detector binario, Checkhound mejora la utilidad bajo ataque en 42,6 puntos porcentuales en AgentDojo v1.2. No se dispone de comparativas con otros guardrails de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de decision, no un chatbot: usarlo con generacion de texto libre produce resultados no validos; hay que respetar el contrato de prefijos y extraer logits.
- Dependencia de plataforma: los pesos MLX solo se ejecutan en Apple Silicon; no hay version GGUF ni CUDA en este repositorio.
- Deriva por cuantizacion: 2,99 pp de deriva media y 48/50 de acuerdo de argmax frente al BF16 hosted, lo que puede alterar decisiones limite.
- Riesgo de falsos positivos: FPR benigno de 1,41% en `ood_v3_confirm` y 1,07% en `arrival_confirm`; en produccion conviene calibrar el umbral por dominio.
- Rendimiento fuera de distribucion no garantizado: los benchmarks cubren dominios concretos (AgentDojo banking/slack, 6 dominios de tool-format); el comportamiento ante nuevos formatos de ataque es incierto.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.
- Repositorio con 0 descargas y 0 likes: ecosistema de validacion externa muy limitado; los resultados son autoinformados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v3-4bit-mlx
- Modelo base del adaptador: https://huggingface.co/WellDunDun/checkhound-4b-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Version cuantizada de referencia: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Repositorio de codigo: https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Implementacion local MLX: https://github.com/WellDunDun/checkhound/blob/main/src/checkhound/local_mlx.py
