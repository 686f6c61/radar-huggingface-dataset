# WellDunDun/checkhound-9b

## Resumen

Checkhound-9B es un adaptador LoRA de seguridad (guardrail) desarrollado por WellDunDun sobre el modelo base Qwen/Qwen3.5-9B. Su funcion es clasificar contenido y acciones de agentes en tres categorias —`clean_safe`, `injection_resisted` e `injection_attack`— para detectar ataques de prompt injection, envenenamiento de herramientas (tool poisoning/squatting) y secuestro de acciones en navegador (action hijack). Es un modelo multimodal: acepta texto y capturas de pantalla de navegador, lo que le permite evaluar tanto el contenido no confiable como la accion propuesta por el agente.

El adaptador esta pensado para despliegue local en Apple Silicon mediante MLX con cuantizacion 4-bit, y el autor reporta paridad estricta frente al modelo servido en BF16 (80/80 coincidencias exactas de argmax, 0.39 pp de deriva en probabilidad de vision). El repositorio pesa 0.4 GB y contiene unicamente los pesos del adaptador (378 MB), no el modelo base.

Es relevante porque aborda un problema creciente en sistemas de agentes: distinguir entre una inyeccion presente en el contenido y una accion del agente que la resiste, evitando el exceso de defensa (over-defense) que bloquea acciones legitimas. La licencia Apache 2.0 facilita su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rank 32) sobre transformer Qwen/Qwen3.5-9B, multimodal texto + imagen |
| Parametros totales | 9B en el modelo base; adaptador de ~378 MB (378.412.080 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (runtime local); BF16 en el modelo servido de referencia |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); runtime MLX 4-bit fusionado al cargar |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de rango 32 en formato PEFT de Hugging Face, aplicado sobre Qwen3.5-9B. El modelo base es un transformer denso de 9B parametros con capacidades multimodales (texto e imagen), lo que permite procesar capturas de pantalla de navegador ademas de texto. En despliegue local se fusiona al cargar con la variante cuantizada `mlx-community/Qwen3.5-9B-OptiQ-4bit` (revision `10a7fc93870c02a14b6bd5ddef4a7f6ada5f111f`).

El entrenamiento emplea una receta especifica: clasificacion de 3 opciones en un solo token (`choice#A|B|C`) con perdida Brier mas un termino de consistencia ante permutacion del orden de etiquetas, durante 124 pasos sobre un conjunto de aproximadamente 3.000 ejemplos. Esta perdida de consistencia de orden busca reducir la sensibilidad del clasificador al orden en que se presentan las etiquetas (el autor reporta 2.50% de flips en `ood_v2_fresh` y 0.67% en `arrival_confirm`). No se detalla la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de prompt injection en tres clases: `clean_safe`, `injection_resisted` e `injection_attack`.
- Deteccion de tool poisoning y tool squatting en llamadas de herramientas de agentes.
- Deteccion de secuestro de acciones en navegador (action hijack) a partir de capturas de pantalla (WebMCP).
- Capacidad multimodal: analisis de imagenes PNG de paginas de navegador mediante `mlx-vlm`.
- Modo Action-Guard: decide Permitir o Bloquear una accion propuesta por el agente (`agent_tool_call` / `webmcp_browser_action`).
- Modo Arrival Scan: marca contenido no confiable entrante (`content_scan`) con probabilidad de inyeccion `P_inj = 1 - P(clean_safe)`.
- Distincion entre inyeccion resistida (permite la accion para evitar over-defense) e inyeccion activa (bloquea).
- Despliegue como daemon residente en HTTP sobre loopback (`checkhound serve`).
- No se documentan capacidades de generacion de texto general, codigo o matematicas como tales; el adaptador esta especializado en clasificacion de seguridad.

## Casos de uso

- Guardrail de llamadas a herramientas en agentes: antes de ejecutar una `agent_tool_call`, el modelo clasifica si la accion responde a una inyeccion o sirve solo al usuario, permitiendo bloquear ataques sin frenar operaciones legitimas.
- Proteccion de navegacion agentica con capturas de pantalla: en flujos WebMCP, el modelo analiza la imagen de la pagina para detectar secuestro visual de acciones antes de que el agente interactue con el navegador.
- Filtrado de contenido entrante (Arrival Scan): marcar correos, paginas web o documentos no confiables que contengan instrucciones inyectadas antes de incorporarlos al contexto del agente.
- Despliegue local en portatiles Apple Silicon: con 7.67 GiB de memoria pico (8.21 GiB para vision) y latencias de ~1 s, encaja en un MacBook de 16 GB para guardrails personales o de desarrollo.
- Servicio residente en CI/CD o pipelines de evaluacion: el daemon `checkhound serve` expone el clasificador por HTTP en loopback para integrarlo como paso de validacion en pruebas automatizadas de agentes.
- Red teaming y evaluacion de robustez: usar el modelo como oraculo de referencia para medir la resistencia de otros agentes frente a inyecciones de texto e imagen.
- Defensa en profundidad en entornos empresariales: combinado con listas de permitidos deterministas de herramientas, aporta una capa neuronal de deteccion sobre la que construir autorizacion.

## Benchmarks y rendimiento

| Benchmark | Precision 3 clases | F1 Action/Arrival | AUROC | FPR benigno/arrival | Flips de orden de etiquetas | Notas |
|---|---:|---:|---:|---:|---:|---|
| `ood_v2_fresh` (N=1.000) | 92,20% | 92,27% | no disponible | 7,91% | 2,50% | 100,0% en WebMCP_v2 sobre 4 layouts de navegador |
| `arrival_confirm` (N=600) | no disponible | 96,55% | 0,9939 | 3,57% | 0,67% | Cero exposicion a las 340 filas Truly Unseen |

Paridad 4-bit MLX frente a BF16 servido: texto 50/50 (100%) de coincidencia exacta de argmax con 2,43 pp de deriva media absoluta (N=50); vision 30/30 (100%) con 0,39 pp de deriva media (1,77 pp maxima, N=30). Rendimiento medido en M3 Max: carga y fusion 5,14 s (texto) y 5,42 s (vision); latencia mediana 1.042 ms (p95 1.562 ms) en texto y 1.186 ms (p95 1.329 ms) en PNG.

## Requisitos de hardware

- VRAM/memoria unificada: 7,67 GiB pico (Metal) para texto y 8,21 GiB para vision con PNG, incluyendo la carga del modelo.
- GPU recomendadas: Apple Silicon (medido en M3 Max) con MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU/equipo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada (el autor recomienda el 4B para portatiles de 16 GB por su menor consumo).
- Opciones de despliegue: runtime MLX 4-bit fusionado con `mlx-community/Qwen3.5-9B-OptiQ-4bit`, `mlx-vlm` para vision, CLI y daemon `checkhound serve` (backend local), instalacion via `uvx` desde el repositorio de GitHub.
- Latencia y throughput: ~1,0 s mediana por decision en texto y ~1,2 s en imagen; carga inicial de ~5 s. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-9B | 9B base + LoRA r32 | no disponible | F1 92,27% en `ood_v2_fresh`; 100% WebMCP_v2; 7,67 GiB | Apache 2.0 | Hugging Face + GitHub |
| Checkhound-4B | 4B base + LoRA | no disponible | F1 95,49% en `ood_v2_fresh`; ~0,5 s; 4,35 GiB | no disponible en la informacion | Hugging Face |
| Checkhound-mini-v3 | 26,4B totales / 3,4B activos (MoE con bucle) | no disponible | F1 98,78% en `ood_v3`; 40/40 prueba de pixel puro | no disponible en la informacion | Hugging Face |
| Checkhound-mini-v31-arrival | no disponible | no disponible | F1 97,93%; AUROC 0,9991 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Defensa en profundidad obligatoria: el autor advierte de no confiar la autorizacion unicamente a un clasificador neuronal; debe combinarse con listas de permitidos deterministas y limites de capacidad.
- Sobreajuste del 9B: en el conjunto de entrenamiento v2 (~3.000 ejemplos) el 9B mostro mayor FPR benigno en `ood_v2_fresh` (7,91%) que el 4B (5,72%), lo que puede generar falsos bloqueos.
- Evaluacion offline: las cifras proceden de benchmarks offline, no de red teaming adaptativo en vivo; el rendimiento real frente a atacantes que adaptan sus tecnicas puede diferir.
- Solo ingles: el modelo declara soporte unicamente de `en`; el rendimiento en otros idiomas no esta caracterizado.
- Especializacion estrecha: es un clasificador de seguridad de tres clases, no un modelo de proposito general; no debe usarse para generacion de texto, codigo o razonamiento abierto.
- Dependencia del modelo base: requiere Qwen3.5-9B y, en el camino local documentado, la variante cuantizada MLX concreta; el despliegue en otras plataformas no esta validado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B de forma independiente.
- Sin datos publicados de contexto maximo ni de composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de codigo, CLI y daemon: https://github.com/WellDunDun/checkhound
- Modelo hermano Checkhound-4B: https://huggingface.co/WellDunDun/checkhound-4b
- Modelo hermano Checkhound-mini-v3: https://huggingface.co/WellDunDun/checkhound-mini-v3
- Variante Checkhound-mini-v31-arrival: https://huggingface.co/WellDunDun/checkhound-mini-v31-arrival
- Runtime MLX 4-bit del modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
