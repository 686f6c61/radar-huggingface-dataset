# outerreaches/inkling-2-mini-looped-fok-sidecars

## Resumen

Inkling 2 Mini Looped FOK Sidecars es un conjunto de artefactos auxiliares (sidecars) en formato GGUF y paquetes de cartuchos de capacidad `.fokpkg` v2 para el modelo base `unsloth/Inkling-2-Mini`, un transformer con bucle (looped transformer) identificado internamente como `inkling2_loop`. No se trata de un modelo de lenguaje completo, sino de una coleccion de bancos de sondas (probes), adaptadores residuales y vectores de direccionamiento que implementan un mecanismo de memoria denominado Feeling-of-Knowing (FOK), junto con un bus de sondas metacognitivas de 32 canales y un sistema de capas aditivas paralelas de 16 ranuras.

El autor, `outerreaches`, publica estos artefactos bajo licencia MIT junto con el codigo del proyecto `looped-fok-memory` (version v0.6.0), que da soporte a dos backends: Loom 0.3.0 sobre AMD ROCm y MLX nativo en Apple Silicon. El objetivo declarado es permitir lectura y escritura unificada de memoria FOK en una sola pasada sobre GPU, manteniendo identidad de bits silenciosa (bit-identity) en turnos generales, es decir, sin alterar la salida del modelo base cuando la memoria no interviene.

El repositorio ocupa 0,3 GB y acumula 414 descargas en el momento de la consulta. Los pesos safetensors declarados suman 1.458.830 parametros, un volumen muy reducido que corresponde a los adaptadores y sondas, no al modelo base. La relevancia actual reside en la propuesta de cartuchos de capacidad intercambiables en caliente (hot-swappable) verificados por SHA-256, un patron poco habitual en el ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) sobre `unsloth/Inkling-2-Mini`; sidecars con sondas FOK, adaptador SwiGLU residual y bus de sondas metacognitivas de 32 canales |
| Parametros totales | 1.458.830 (safetensors del repo de sidecars; el modelo base no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona `scope=6` para cache KV en el vector `v_oracle`, sin especificar ventana) |
| Tipos de cuantizacion | F32 en los tensores GGUF de los sidecars; el modelo base se referencia como cuantizado (`base_model:quantized:unsloth/Inkling-2-Mini`) sin detallar el esquema |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (F32) para sidecars y adaptadores; `.fokpkg` v2 (zip con `manifest.json`, `adapter.gguf`, `probe.npz`, `ref_gate.npz`, `memories.jsonl`); safetensors en el repo |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con bucle (`inkling2_loop`), es decir, un transformer que reaplica bloques de forma iterativa. Sobre esa base, este repositorio aporta tres sidecars GGUF en F32: un banco de sondas de codificacion (`fok_bank_coding.gguf`, 5,84 MB, 9 tensores) con sonda ortogonal de lectura y escritura FOK en la pasada 0, una sonda de categoria de 5 vias y un lector Coda SiLU de 64 unidades; un adaptador residual SwiGLU post-Coda de 3,54 M de parametros con `hidden = 512` en la ranura 0 (`fok_coda_adapter.gguf`, 14,16 MB); y un cartucho de habilidad Rust independiente de 7,08 M de parametros con `hidden = 1024` en la ranura 1 (`fok_skill_rust_v2_h1024.gguf`, 28,31 MB).

El mecanismo FOK se organiza en 16 ranuras de capas aditivas paralelas y un bus de sondas de 32 canales. Los cartuchos `.fokpkg` v2 son archivos zip autocontenidos y verificados por SHA-256 que incluyen manifiesto, adaptador opcional `h=1024`, sonda de enrutador calibrada en la pasada 0 (`probe.npz`) y, en su caso, tarjetas de referencia (`memories.jsonl`) con una puerta de referencia en NumPy puro (`CalibratedRefGate`). Se montan en caliente en `~/.local/share/looped-fok/cartridges/` mediante `looped-fok cartridges mount <name>` o el panel `/dashboard` Cartridge Bay. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo menciona regularizacion KL en el adaptador post-Coda y calibracion de sondas.

## Capacidades

- Memoria FOK de lectura y escritura unificada en una sola pasada sobre GPU, con identidad de bits silenciosa en turnos generales (la salida del modelo base no se altera cuando la memoria no interviene).
- Capas aditivas paralelas de 16 ranuras para combinar cartuchos de capacidad sin reentrenamiento.
- Bus de sondas metacognitivas de 32 canales para inspeccionar el estado interno del modelo.
- Cartuchos de habilidad intercambiables en caliente: Rust Systems v2, Three.js r160 y GLSL, Z3 SMT, edicion de modelos pequenos, escritura humana anti-slop.
- Cartuchos hibridos con adaptador y puerta de referencia: SPICE analogico y de potencia, RF y microondas, forja de modelos pequenos.
- Cartuchos de solo referencia con tarjetas documentales y `CalibratedRefGate` (por ejemplo, auditorias de electronica y forja de meta-cartuchos).
- Soporte de servidor MCP opcional para integracion con agentes.
- No se declaran capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Verificacion formal de codigo: el cartucho `z3.fokpkg` eleva `verify_pass@1` de 60 % a 80 % con AUC de 0,99997, adecuado para pipelines que validan invariantes SMT antes de fusionar cambios.
- Desarrollo en Rust en produccion: el cartucho `rust.fokpkg` reporta 92 % de `clippy_clean@1` y 96 % de `test_pass@1`, util para asistentes de codigo que deben respetar las reglas de Clippy y las pruebas del proyecto.
- Auditoria de disenos electronicos: `electronics-audits.fokpkg` pasa de 44 % a 88 % con 5/5 verdaderos positivos y 0/19 falsos positivos, aplicable a revision de esquematicos y hojas de datos.
- Simulacion analogica y de potencia: `electronics-spice.fokpkg` con adaptador `h=1024` y AUC de 1,0000 sirve para generar y revisar netlists de ngspice-42 en flujos de diseno de circuitos.
- Diseno de radiofrecuencia: `rf-microwave.fokpkg` mejora en 50 puntos porcentuales frente a la base en tareas de parametros S, util para asistencia en ajuste de filtros y amplificadores.
- Graficos 3D procedurales: `threejs-v2.fokpkg` (Three.js r160 y shaders GLSL) permite generar escenas y shaders en asistentes de desarrollo web.
- Estilo de escritura: `humanwrite-v2.fokpkg` aplica 7 veces `PASS_ALL` y 10 veces `voice_clean` en la ranura 13 de estilo, util para limpiar texto generado antes de publicacion.
- Edicion y destilado de modelos pequenos: `small-model-forge.fokpkg` mejora de 16,7 % a 83,3 % con 4,27 veces mas velocidad en evaluacion GGUF y LoRA sin gradientes.
- Despliegue de agentes con memoria persistente: el servidor MCP opcional y los cartuchos montados en caliente permiten a un agente cargar habilidades segun la tarea sin reiniciar el proceso.

## Benchmarks y rendimiento

Los datos disponibles son metricas internas de los cartuchos, no benchmarks estandar de LLM. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Cartucho | Metrica | Resultado |
|---|---|---|
| `z3.fokpkg` | `verify_pass@1` | 60 % -> 80 %; AUC 0,99997 |
| `rust.fokpkg` | `clippy_clean@1` / `test_pass@1` | 92 % / 96 %; AUC de negativos duros 0,9975 |
| `electronics-audits.fokpkg` | Verdaderos positivos / falsos positivos | 5/5 TP, 0/19 FP; 44 % -> 88 % |
| `electronics-spice.fokpkg` | AUC | 1,0000 |
| `rf-microwave.fokpkg` | Mejora frente a base | +50 pp |
| `humanwrite-v2.fokpkg` | `PASS_ALL` / `voice_clean` | 7x / 10x; AUC 1,0000 |
| `threejs-v2.fokpkg` | AUC | 1,0000 |
| `small-model-forge.fokpkg` | Precision @ high/16K; velocidad | 16,7 % -> 66,7 % -> 83,3 %; 4,27x mas rapido; AUC 1,0000 |
| `cartridge-forge.fokpkg` | TP / FP; REF_ONLY | 9/9 TP, 0/19 FP; 81,2 % |
| `fok_bank_coding.gguf` | Coseno lectura/escritura FOK | -0,0124 (ortogonalidad) |

## Requisitos de hardware

- VRAM estimada: los sidecars suman menos de 50 MB en F32 (5,84 + 14,16 + 28,31 MB), por lo que el consumo adicional sobre el modelo base es marginal; no disponible la VRAM total necesaria para el modelo base.
- GPU compatibles: AMD con ROCm a traves de Loom 0.3.0 y Apple Silicon mediante MLX nativo; no se detallan modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: los sidecars si, dado su tamano; el modelo base depende de su propia cuantizacion, no especificada.
- Opciones de despliegue: Loom 0.3.0 (ROCm), MLX en Apple Silicon, servidor MCP opcional; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta una mejora de 4,27 veces en velocidad para el flujo de evaluacion del cartucho `small-model-forge`.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de sidecars FOK con cartuchos de capacidad verificados por SHA-256 sobre un transformer con bucle; el ecosistema habitual de adaptadores (LoRA, PEFT) no ofrece un equivalente directo a este mecanismo de memoria y bus de sondas.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere el modelo base `unsloth/Inkling-2-Mini` y el runtime `looped-fok-memory` v0.6.0 para funcionar.
- Dependencia de backend: solo se documentan Loom 0.3.0 sobre AMD ROCm y MLX en Apple Silicon; no hay soporte declarado para CUDA, vLLM ni llama.cpp.
- Idiomas soportados no declarados; no se puede garantizar comportamiento multilingue.
- Las metricas reportadas son internas del autor y no han sido verificadas de forma independiente; los AUC de 1,0000 en varios cartuchos deben interpretarse con cautela.
- Riesgo de alucinacion no evaluado en la informacion disponible; los cartuchos de solo referencia dependen de tarjetas documentales que pueden quedar desactualizadas.
- Los cartuchos hibridos y de habilidad incorporan adaptadores de 3,54 M de parametros; su efecto sobre la salida del modelo base fuera de las tareas previstas no esta cuantificado.
- Licencia MIT permite uso comercial, pero la licencia del modelo base (`unsloth/Inkling-2-Mini`) debe verificarse por separado.
- La verificacion SHA-256 es obligatoria antes de montar cartuchos; un paquete corrupto o manipulado podria alterar el comportamiento del modelo sin aviso.
- El repositorio tiene solo 1 like y 414 descargas, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/outerreaches/inkling-2-mini-looped-fok-sidecars
- Codigo, proxy, constructor de 16 ranuras, servidor MCP y documentacion: https://github.com/outerreaches/looped-fok-memory
- Release v0.6.0: https://github.com/outerreaches/looped-fok-memory/releases/tag/v0.6.0
- Documentacion del servidor: https://github.com/outerreaches/looped-fok-memory/blob/main/server/README.md
- Documentacion de cartuchos de capacidad: https://github.com/outerreaches/looped-fok-memory/blob/main/docs/capability_cartridges.md
- Documentacion de arquitectura: https://github.com/outerreaches/looped-fok-memory/blob/main/docs/architecture.md
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini
