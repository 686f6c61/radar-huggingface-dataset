# ridloabelian/nusaagri-qwen3-8b-mlx-4bit

## Resumen

NusaAgri-8B v1.0 (MLX 4-bit) es la version cuantizada a 4 bits para Apple Silicon del modelo NusaAgri-8B v1.0, un LLM especializado en agronomia indonesia (PHT/IPM, acuicultura y meteorologia maritima BMKG). Lo desarrolla ridloabelian (Ridlo Abelian) dentro del ecosistema NusaStack, y se obtiene fusionando el modelo base Qwen/Qwen3-8B con el adaptador PEFT LoRA ridloabelian/nusaagri-qwen3-8b-lora mediante `merge_and_unload`, seguido de una conversion con `mlx_lm.convert`.

El modelo resuelve la necesidad de inferencia local en hardware Apple (unified memory) de un asistente conversacional bilingue indonesio-ingles con orientacion tecnica al sector agrario. La cuantizacion MLX 4-bit (`q-bits=4`, `q-group-size=64`) permite ejecutarlo con aproximadamente 6 GB de memoria unificada, lo que lo hace viable en Macs de 16 GB o superiores.

Es relevante ahora porque combina una licencia permisiva (Apache-2.0), un formato nativo para Apple Silicon y un conjunto de artefactos asociados (adaptador LoRA, cuantizacion GGUF, dataset de benchmark y Space de demostracion) orientados a un caso de uso soberano y de nicho: IA en indonesio aplicada a agricultura y pesca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | No disponible en la informacion proporcionada (el tag "8B" sugiere ~8.000 millones, dato no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`); existe version GGUF Q4_K_M en repositorio separado |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit affine) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de la familia Qwen3, sobre el que se aplica un adaptador PEFT LoRA entrenado por el autor (ridloabelian/nusaagri-qwen3-8b-lora) para especializarlo en agronomia indonesia, practicas de gestion integrada de plagas, acuicultura y datos maritimos de BMKG. El adaptador se fusiona con el modelo base (`merge_and_unload`) y el resultado se cuantiza a 4 bits con `mlx_lm.convert`.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El autor incluye verificacion mediante un test de humo de inferencia (`mlx_smoke_test.txt`) y sumas de comprobacion (`checksums.sha256`). El modelo se enmarca en el informe tecnico NusaStack v2.4 y NusaBench 1.0 (arXiv:2612.31735).

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Conocimiento especializado en agronomia indonesia: control integrado de plagas (PHT/IPM), cultivos, acuicultura y meteorologia maritima (BMKG).
- Razonamiento tecnico aplicado a escenarios agrarios (por ejemplo, gestion de la wereng batang coklat en arrozales).
- Cuantizacion optimizada para inferencia local en Apple Silicon mediante MLX.
- Compatible con los flujos de `mlx_lm.generate` y `mlx_lm.chat`.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think del modelo base no mencionadas para esta variante).

## Casos de uso

- Asistencia tecnica agraria en campo: el modelo responde consultas en indonesio sobre manejo de plagas y cultivos, util para extensionistas y agricultores que trabajan en local sin depender de la nube.
- Consulta meteorologica y maritima: integrado en una aplicacion que traduzca y explique avisos de BMKG para cooperativas pesqueras y operadores maritimos.
- Acuicultura: soporte en diagnostico de practicas de piscicultura y gestion de estanques mediante conversaciones tecnicas en indonesio.
- Inferencia local en portatiles Apple: despliegue en Macs de 16 GB o superiores con `mlx_lm.chat` para uso offline en zonas rurales con conectividad limitada.
- Educacion y formacion: material de estudio interactivo para escuelas tecnicas agrarias, aprovechando el formato conversacional bilingue.
- Integracion en el ecosistema NusaStack: uso como componente de asistencia conversacional en el Space de demostracion (ridloabelian/nusaagri-playground) y en pipelines propios via `mlx-lm`.
- Evaluacion comparativa: punto de partida para medir el impacto de la especializacion LoRA y la cuantizacion 4-bit frente al modelo base Qwen3-8B usando el dataset NusaAgri Benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: aproximadamente 6 GB segun el autor; se recomienda Mac con 16 GB o mas para contextos largos.
- Hardware objetivo: Apple Silicon (chips M-series) con MLX.
- No cabe en GPUs de consumidor con CUDA mediante este formato; para esas plataformas el autor publica una variante GGUF Q4_K_M en ridloabelian/nusaagri-qwen3-8b-gguf.
- Despliegue: `mlx_lm.generate` y `mlx_lm.chat` (libreria mlx-lm).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ridloabelian/nusaagri-qwen3-8b-mlx-4bit | ~8B (no verificado) | no disponible | MLX 4-bit safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | ~8B | no disponible en la informacion | safetensors | Apache-2.0 | Hugging Face |
| ridloabelian/nusaagri-qwen3-8b-gguf | ~8B (no verificado) | no disponible | GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| ridloabelian/nusaagri-qwen3-8b-lora | adaptador sobre Qwen3-8B | no disponible | PEFT LoRA | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: cabe esperar cierta degradacion de calidad frente al modelo en precision original, especialmente en tareas de razonamiento complejo y contextos largos.
- El modelo esta especializado en indonesio-ingles y en dominios agrarios/maritimos; fuera de esos ambitos y lenguas su rendimiento no esta documentado.
- Riesgo de alucinacion en recomendaciones tecnicas agricolas y climaticas: en un dominio sensible conviene validar con fuentes oficiales (BMKG, autoridades agrarias).
- La version MLX solo funciona en Apple Silicon; para otros entornos hay que usar la variante GGUF o el modelo base.
- No se documentan restricciones adicionales aparte de la licencia Apache-2.0 (uso comercial permitido), pero la capa LoRA original no indica licencia propia en la informacion disponible; conviene verificar el repositorio del adaptador antes de distribuir derivados.
- Los datos de parametros no estan verificados explicitamente por el autor; el recuento de parametros del repositorio aparece sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Version GGUF: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space interactivo: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
