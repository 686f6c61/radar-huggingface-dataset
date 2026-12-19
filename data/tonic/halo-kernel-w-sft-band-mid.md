# Tonic/halo-kernel-w-sft-band-mid

## Resumen

`halo-kernel-w-sft-band-mid` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parametros con ventana de contexto de 262.144 tokens. Lo desarrolla el usuario Tonic (equipo liderado por @Josephrp) en el marco de la White Circle Halo Competition, en la pista `ft-hf` con fecha de corte el 10 de diciembre de 2026.

El adaptador esta especializado en la tarea de "kernel writing" (generacion de kernels, presumiblemente GPU), segun se deduce del tag `kernel-sft` y del nombre del repositorio. Se entreno con rango LoRA 64, learning rate 1e-4, una epoca y base en bf16, sobre 1.955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`. El entrenamiento se realizo en una RTX 4090 en Daytona.

Su relevancia es acotada: se trata de un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluacion publicados todavia ("training/eval in progress"). Resulta util como ejemplo de flujo de fine-tuning LoRA de bajo coste sobre un modelo de 4B para una tarea tecnica concreta, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el base Qwen3-4B-Instruct-2507 soporta hasta 262.144 tokens |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion aplicable al base: GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 64 |
| Learning rate | 1e-4 |
| Epocas | 1,0 |
| Precisión de entrenamiento | bf16 (base) |
| Dataset de entrenamiento | 1.955 filas verificadas de `Tonic/halo-kernel-traj-v2/sft.jsonl` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 acoplado a `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only denso de 4B parametros afinado por instrucciones. El adaptador se entreno con el script `scripts/training/sft.py` del proyecto Halo, con learning rate 1e-4, una sola epoca y el modelo base congelado en bf16. El conjunto de entrenamiento consta de 1.955 filas verificadas extraidas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a la generacion de kernels.

No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores al SFT, ni la composicion detallada del dataset (proporcion de ejemplos por lenguaje, longitud media, filtros de verificacion). Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. El entrenamiento se llevo a cabo en una unica RTX 4090, lo que confirma que el procedimiento es viable en hardware de consumo.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo, con especializacion declarada en escritura de kernels (`kernel-sft`).
- Seguimiento de instrucciones y modo de razonamiento del base Qwen3 (etiquetas think), segun las caracteristicas del modelo original.
- Soporte de tool calling y function calling: heredado del base, no verificado en el adaptador.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, no verificadas tras el SFT.
- Capacidades multilingues: no disponibles en la ficha; dependen del base Qwen3, que soporta mas de 100 idiomas.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Generacion asistida de kernels GPU: el adaptador se entreno especificamente sobre trayectorias de escritura de kernels, por lo que puede emplearse para proponer implementaciones iniciales de kernels CUDA o Triton a partir de una especificacion funcional.
- Prototipado de operadores en investigacion: util para generar variantes de kernels (por ejemplo, fusion de operaciones o tiling) que luego se validan manualmente con tests de correccion.
- Fine-tuning de bajo coste como referencia: el flujo completo (LoRA r=64, 1 epoca, 1.955 filas, una RTX 4090) sirve como plantilla reproducible para adaptar modelos de 4B a dominios tecnicos estrechos.
- Evaluacion comparativa en competiciones: el artefacto esta disenado para la pista `ft-hf` de la White Circle Halo Competition, por lo que su uso principal es participar en la evaluacion automatica de la competicion.
- Educacion y experimentacion con PEFT: permite estudiar el efecto de un SFT corto sobre un modelo instruct de 4B en una tarea de codigo especializada.
- Base para iteraciones posteriores: al ser un adaptador ligero (0,1 GB), se puede combinar o continuar entrenando con datos adicionales sin recalcular el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el entrenamiento y la evaluacion estan en curso ("training/eval in progress") y que los resultados se publicaran automaticamente en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB.
- GPU recomendadas: RTX 4090 (usada para el entrenamiento), A100, H100 o cualquier GPU con al menos 8 GB para el base en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3070/4060 Ti en adelante) y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama para el base cuantizado; el adaptador PEFT se carga con la libreria `peft` sobre el base en frameworks como Transformers o vLLM (soporte de adaptadores LoRA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-band-mid | 4B (base) + LoRA r=64 | No disponible (base: 262.144) | Escritura de kernels | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Uso general instruct | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Codigo general | apache-2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128.000 | Codigo general | Licencia propia | Hugging Face |

La comparativa con modelos de codigo general es orientativa: el adaptador de Tonic esta especializado en kernels, una tarea mas estrecha, y no dispone de resultados publicados que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay benchmarks ni resultados de la competicion en el momento de la consulta.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; en generacion de codigo puede producir APIs o funciones inexistentes, especialmente en kernels de bajo nivel.
- Limitaciones de contexto o idioma: no documentadas para el adaptador; dependen del base. El dataset de SFT (1.955 filas) es pequeno, por lo que la especializacion puede ser fragil fuera de la distribucion de entrenamiento.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribucion; el modelo base Qwen3-4B-Instruct-2507 tambien es apache-2.0.
- Caveats para produccion: el modelo es un artefacto de competicion con 0 descargas; no hay garantia de mantenimiento, versionado ni soporte. El adaptador debe combinarse con el base exacto (`Qwen/Qwen3-4B-Instruct-2507`) para funcionar correctamente.
- El contenido de la model card se actualiza automaticamente desde `Tonic/halo-demo-v1`, por lo que los resultados pueden cambiar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-mid
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento (referenciado en la model card): `Tonic/halo-kernel-traj-v2/sft.jsonl`
- Repositorio de resultados de la competicion (referenciado en la model card): `Tonic/halo-demo-v1`
- White Circle Halo Competition: no se ha encontrado URL publica en la busqueda web.
- No se han encontrado otros enlaces relevantes (papers, blogs o demos) en la busqueda web; los resultados de busqueda para "Tonic" corresponden a entidades no relacionadas (Tonic App, agua tonica, ToNIC Inserm, Etonic).
