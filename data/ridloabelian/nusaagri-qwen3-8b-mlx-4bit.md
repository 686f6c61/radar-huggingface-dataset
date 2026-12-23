# ridloabelian/nusaagri-qwen3-8b-mlx-4bit

## Resumen

NusaAgri-8B v1.0 (MLX 4-bit) es una cuantización en 4 bits para Apple Silicon del modelo NusaAgri-8B v1.0, un LLM especializado en agronomía indonesia (gestión integrada de plagas, acuicultura y meteorología marítima del BMKG). Lo desarrolla el autor ridloabelian y se obtiene fusionando el modelo base Qwen/Qwen3-8B (licencia Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusaagri-qwen3-8b-lora mediante `mlx_lm.convert`.

El modelo está pensado para inferencia local en Macs con chip Apple Silicon, con un requisito mínimo de unos 6 GB de memoria unificada y una recomendación de 16 GB o más para contextos largos. El repositorio ocupa 4,6 GB y los pesos se distribuyen en formato MLX 4-bit affine safetensors con `q-bits=4` y `q-group-size=64`. Forma parte del ecosistema NusaStack v2.4 y NusaBench 1.0, descrito en el informe técnico arXiv:2612.31735.

Su relevancia actual radica en ofrecer un modelo de dominio agrícola en indonesio e inglés, ejecutable en hardware de consumo sin GPU dedicada, con alternativas publicadas en GGUF/Ollama y un espacio de demostración interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a 4 bits en MLX |
| Parametros totales | No disponible (modelo base Qwen3-8B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`); existe variante GGUF `Q4_K_M` en otro repo |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX 4-bit (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-8B, un transformer decoder-only de la familia Qwen3, al que se le aplicó un ajuste fino con un adaptador PEFT LoRA (ridloabelian/nusaagri-qwen3-8b-lora) orientado a agronomía indonesia, acuicultura y meteorología marítima. Posteriormente, el adaptador se fusionó con `merge_and_unload` y el resultado se cuantizó a 4 bits con `mlx_lm.convert` usando grupos de 64 pesos.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor publica un dataset de evaluación asociado (ridloabelian/nusaagri-bench) y un informe técnico (arXiv:2612.31735) que describe el ecosistema NusaStack y los benchmarks NusaBench 1.0, pero los detalles de entrenamiento no aparecen en la model card.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Conocimiento de dominio agronómico: gestión integrada de plagas (PHT/IPM), cultivos como el arroz y plagas como el wereng batang coklat.
- Conocimiento de acuicultura y de meteorología marítima del BMKG.
- Inferencia local en Apple Silicon mediante `mlx-lm` (generación y modo chat).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Asistencia agronómica en campo: un técnico agrícola consulta en indonesio sobre el control del wereng batang coklat en arrozales y recibe recomendaciones de PHT; el ajuste LoRA en dominio agrícola y el soporte nativo de indonesio lo hacen adecuado para este escenario.
- Consultas de acuicultura: piscicultores plantean dudas sobre manejo de cultivos acuícolas en indonesio, aprovechando el ajuste específico del adaptador.
- Información meteorológica marítima: pescadores o gestores consultan interpretaciones de datos del BMKG en indonesio, dado el entrenamiento del adaptador en esta temática.
- Despliegue local en portátiles Mac: investigadores y desarrolladores ejecutan el modelo en un Mac con 16 GB de memoria unificada sin GPU dedicada, gracias a la cuantización MLX 4-bit de ~6 GB mínimos.
- Evaluación de modelos de dominio: investigadores usan el modelo junto con el dataset nusaagri-bench para medir rendimiento en tareas agrícolas en indonesio.
- Prototipado en el espacio interactivo: el playground de Hugging Face permite probar el modelo sin instalación local antes de integrarlo en una aplicación.
- Aplicaciones educativas bilingües: materiales de formación agraria en indonesio e inglés generados o resumidos con el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el dataset ridloabelian/nusaagri-bench y el informe arXiv:2612.31735, pero no incluye cifras de evaluación en el repositorio.

## Requisitos de hardware

- Memoria mínima estimada: ~6 GB de memoria unificada según la model card; se recomienda un Mac con 16 GB o más para contextos largos.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/AMD en este formato.
- Tamaño del repositorio: 4,6 GB.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`); existe una variante GGUF `Q4_K_M` en ridloabelian/nusaagri-qwen3-8b-gguf para Ollama y llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaAgri-8B MLX 4-bit | Base Qwen3-8B (recuento no verificado) | No disponible | Apache-2.0 | MLX 4-bit safetensors | Ajuste LoRA en agronomía indonesia, solo Apple Silicon |
| NusaAgri-8B GGUF Q4_K_M | Base Qwen3-8B | No disponible | Apache-2.0 | GGUF Q4_K_M | Misma familia, para Ollama/llama.cpp |
| Qwen/Qwen3-8B | ~8B (según nombre del modelo) | No disponible en esta ficha | Apache-2.0 | Safetensors | Modelo base generalista, sin ajuste agrícola |
| NusaAgri-8B LoRA | Base Qwen3-8B | No disponible | Apache-2.0 | Adaptador PEFT | Adaptador sin cuantizar, requiere el base |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el ajuste se centra en agronomía indonesia, acuicultura y meteorología marítima; fuera de ese ámbito el rendimiento puede degradarse respecto al modelo base.
- Idiomas limitados a indonesio e inglés; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación en recomendaciones técnicas agrícolas; no debe usarse como única fuente en decisiones críticas de cultivo o seguridad marítima.
- La cuantización a 4 bits puede introducir pérdida de precisión frente al modelo fusionado en precisión completa.
- Exclusivo de Apple Silicon en este formato; para otros entornos debe usarse la variante GGUF u otra.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y del dataset de evaluación asociado.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Espacio interactivo: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe técnico: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
