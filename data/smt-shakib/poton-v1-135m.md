# smt-shakib/Poton-v1-135M

## Resumen

Poton-v1-135M es un modelo de lenguaje decoder-only de 136,18 millones de parámetros entrenado íntegramente desde inicialización aleatoria (sin destilación ni pesos preentrenados) por MD Shakib Mojumder Shuvon dentro de la iniciativa independiente Project Galaxies. Su objetivo es demostrar que es posible construir un stack completo de preentrenamiento y postentrenamiento de un SLM (small language model) sobre GPUs NVIDIA Tesla T4 accesibles, empleando optimización híbrida Muon + AdamW, planificación Warmup–Stable–Decay (WSD) y atención agrupada por consultas (GQA) con ventana deslizante local intercalada con atención global.

El modelo aborda el problema del sobredimensionamiento en tareas cotidianas: en lugar de recurrir a clústeres masivos para borradores rápidos, enrutamiento de intenciones o resúmenes breves, Poton-v1 ofrece una huella de aproximadamente 272 MB en FP16 y velocidades de 20 a 25 tokens por segundo en CPU de escritorio. Está pensado como un checkpoint fundacional abierto y honesto, previo a preentrenamientos de mayor horizonte y a modelos escalados del proyecto.

La relevancia actual reside en su carácter reproducible y educativo: documenta empíricamente decisiones de arquitectura y optimización a escala de 136M, se distribuye con licencia Apache 2.0 y formato SafeTensors estándar, y sirve como referencia para investigadores que quieran validar recetas de entrenamiento en hardware de gama baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y atención local/global intercalada (sliding-window attention), SwiGLU y RoPE |
| Parámetros totales | 136.179.456 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en SafeTensors; FP16/BF16 en GPU y FP32 en CPU según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (model.safetensors, ~272 MB) |

## Arquitectura y entrenamiento

Poton-v1 es un transformer decoder-only de 136M parámetros diseñado específicamente para hardware de baja VRAM. Incorpora atención agrupada por consultas (GQA) con un esquema intercalado de atención local con ventana deslizante y atención global, codificaciones posicionales rotatorias (RoPE) y activación SwiGLU en las capas feed-forward. La implementación es una arquitectura PyTorch personalizada que se carga mediante `trust_remote_code=True`, con módulos `modeling_poton.py` y `configuration_poton.py` independientes.

El entrenamiento se realizó desde inicialización aleatoria sobre GPUs Tesla T4, empleando un optimizador híbrido Muon + AdamW con planificación Warmup–Stable–Decay (WSD) con cooldown coseno y una pérdida auxiliar Z-loss. El preentrenamiento usó el dataset FineWeb-Edu y el postentrenamiento supervisado (SFT) se hizo sobre SmolTalk (HuggingFaceTB/smol-smoltalk). La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat integrada (`apply_chat_template`) y soporte de turnos usuario/asistente.
- Seguimiento de instrucciones mediante fine-tuning supervisado sobre SmolTalk.
- Razonamiento básico y respuestas a preguntas cotidianas, acorde a su escala de 136M.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Diseñado para inferencia en edge y CPU, con velocidad de 20 a 25 tok/s en CPU de escritorio.

## Casos de uso

- Enrutamiento de intenciones en asistentes locales: el modelo puede clasificar la intención de una consulta breve en un pipeline de voz o chat, ejecutándose en CPU con ~545 MB de RAM y baja latencia, lo que permite desplegarlo en dispositivos sin GPU.
- Borradores rápidos y resúmenes cortos: adecuado para generar primeras versiones de correos, notas o resúmenes de pocas frases en herramientas de productividad, gracias a su reducido tamaño y velocidad en hardware modesto.
- Prototipado e investigación educativa: sirve como banco de pruebas reproducible para validar recetas de preentrenamiento (Muon + AdamW, WSD, Z-loss) en GPUs T4, sin necesidad de clústeres.
- Chat de soporte de primer nivel en inglés: puede gestionar conversaciones multi-turno simples con plantilla de chat integrada, derivando consultas complejas a modelos mayores.
- Filtrado y etiquetado ligero de texto: clasificación de fragmentos, detección de temas o generación de etiquetas en pipelines de datos que requieren un modelo pequeño y económico.
- Despliegue en edge y dispositivos con recursos limitados: con ~272 MB en FP16, cabe en GPUs de consumo y en sistemas embebidos con suficiente RAM, permitiendo asistentes offline.
- Generación de texto en entornos con restricciones de energía: su bajo consumo computacional lo hace apto para aplicaciones donde el coste energético es crítico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Language Modeling | FineWeb-Edu (held-out val shard, 49k tokens) | Cross-Entropy | 2,7791 |
| Language Modeling | FineWeb-Edu (held-out val shard, 49k tokens) | Perplexity | 16,10 |
| Instruction Following (SFT) | SmolTalk held-out validation split | Cross-Entropy | 1,4187 |
| Instruction Following (SFT) | SmolTalk held-out validation split | Perplexity | 4,13 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~272 MB en FP16/BF16 en GPU; ~545 MB de RAM en FP32 en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; entrenado en NVIDIA Tesla T4, funciona en RTX 4090, A100, H100 y GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con más de 1 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ~20–25 tok/s en CPU de escritorio; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| Poton-v1-135M | 136,18M | no disponible | Apache 2.0 | en | SafeTensors |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens (referencia pública) | Apache 2.0 | en (multilingüe parcial) | SafeTensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 tokens (referencia pública) | Apache 2.0 | multilingüe | SafeTensors, GGUF |

La comparación con SmolLM-135M y Qwen2.5-0.5B se ofrece como referencia de categoría; los datos de contexto y parámetros de esos modelos provienen de sus fichas públicas y no de la información proporcionada para Poton-v1. No se dispone de benchmarks comparativos directos.

## Limitaciones y advertencias

- Modelo de 136M parámetros: capacidad de razonamiento y conocimiento del mundo limitada; propenso a errores factuales y alucinaciones, especialmente en preguntas abiertas.
- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agénticos complejos.
- Se recomienda evitar decodificación greedy (temperature=0.0) por riesgo de repeticiones; usar temperature 0.35–0.45, top_p 0.90 y repetition_penalty 1.12.
- Los prompts de sistema deben ser breves o omitirse, ya que la mayoría de las conversaciones de SFT fueron turnos directos usuario→asistente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad ni soporte; los benchmarks declarados no están verificados.
- El modelo es un checkpoint fundacional v1; el propio autor lo describe como base para futuros preentrenamientos más largos.

## Enlaces

- Hugging Face: https://huggingface.co/smt-shakib/Poton-v1-135M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Project Galaxies: no disponible (no se proporciona URL en la información)
- Paper, blog o demo: no disponible en la información proporcionada
