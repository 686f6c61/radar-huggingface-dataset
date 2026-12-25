# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B (también presentado en la model card como SymbioticLM-8B) es un ajuste del modelo Qwen3-8B de Alibaba, desarrollado por el autor de Hugging Face reaperdoesntknow dentro de lo que denomina Convergent Intelligence LLC: Research Division. Se presenta como un modelo híbrido de razonamiento simbólico y generación de lenguaje, que añade procesadores simbólicos modulares y un búfer de memoria persistente de 2048 vectores sobre el transformer rotatorio de Qwen3-8B.

El modelo está orientado a conversación general, encadenamiento lógico, generación de teoremas y razonamiento estructurado con memoria entre turnos. No obstante, la mayor parte de las innovaciones descritas (módulos ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor, modo Dream) aparecen únicamente en la model card sin artefactos de código, papers publicados ni resultados de evaluación que las respalden, por lo que deben tratarse con cautela.

Con 8.190.735.360 parámetros totales, licencia AFL-3.0 y un repositorio de 43,1 GB, el modelo se publica en formato safetensors y PyTorch, con tokenizador y tokens especiales propios. Su relevancia actual es limitada: acumula 2.858 descargas y 8 likes, y el autor lo enmarca en un marco teórico propio (Discrepancy Calculus) cuya publicación está anunciada pero no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer rotatorio Qwen3-8B con módulos simbólicos adicionales declarados por el autor |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos en safetensors y PyTorch; no hay GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y PyTorch (model.bin, model.safetensors, memory.pt) |

## Arquitectura y entrenamiento

El backbone es el transformer rotatorio de Qwen3-8B (Qwen/Qwen3-8B). Sobre él, el autor declara una dimensión simbólica de 4096 y cuatro módulos simbólicos: ThoughtDynamicsLNN (atención LSTM multi-cabeza), CrystallineProcessor (GNN con DNAConv), LiquidThoughtProcessor (plegado recurrente de símbolos) y HelicalDNAProcessor (proyección lineal helicoidal). Además, incorpora un búfer de memoria de 2048 vectores en float32 con recuperación sensible a la entropía y un modo Dream que genera cognición simbólica offline.

Los datos de entrenamiento declarados se limitan al dataset 0xZee/dataset-CoT-Advanced-Calculus-268. No se especifica el número de tokens, la composición completa del corpus ni si hubo RLHF, DPO o SFT. La model card indica explícitamente que el modelo no está ajustado por instrucciones. Tampoco se documenta el procedimiento de mezcla de pesos ni cómo se integran los módulos simbólicos en la inferencia estándar de Transformers; el marco teórico citado (Discrepancy Calculus, DOI 10.57967/hf/8194) figura como pendiente de publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento simbólico y encadenamiento lógico, según la model card.
- Generación de teoremas y pruebas matemáticas (tokens especiales `<THM>`, `<PROOF>`, `<D_EPS>`).
- Memoria persistente entre turnos mediante un búfer de 2048 vectores simbólicos.
- Modo Dream de generación offline de cognición simbólica (declarado, sin documentación técnica).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutoría con memoria entre turnos: el búfer de 2048 vectores permitiría mantener el hilo de una explicación matemática a lo largo de una sesión, aunque la ausencia de evaluación pública hace recomendable validar el comportamiento real antes de desplegarlo.
- Asistencia a la investigación en cálculo avanzado: el ajuste sobre el dataset CoT de cálculo avanzado lo hace candidato para generar cadenas de razonamiento paso a paso en ejercicios de cálculo.
- Generación de borradores de pruebas matemáticas: los tokens especiales `<THM>` y `<PROOF>` permiten estructurar la salida en enunciado y demostración, útil como punto de partida para revisión humana.
- Prototipos de diálogo con contexto persistente: para experimentos académicos sobre memoria conversacional, siempre que se siembre activamente la memoria, tal como advierte el autor.
- Evaluación comparativa de técnicas de razonamiento simbólico: sirve como referencia en estudios que comparen transformers puros frente a arquitecturas híbridas declaradas.
- Generación de texto en inglés con requisitos de licencia permisiva: la AFL-3.0 permite uso comercial con condiciones, lo que facilita su integración en productos propietarios frente a licencias más restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8,19 mil millones de parámetros), más overhead de activaciones y del búfer de memoria; en la práctica, se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB (no se publican pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100 40 GB, H100 o L40S para producción; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers y text-generation-inference (el Hub marca endpoints_compatible); no se proporcionan pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Symbiotic-8B | 8,19 B | No disponible | AFL-3.0 | Hugging Face, safetensors y PyTorch |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en la información | Apache 2.0 | Hugging Face, ampliamente soportado |
| Symbiotic-1B | No disponible | No disponible | No disponible | Hugging Face |
| Symiotic-14B | No disponible | No disponible | No disponible | Hugging Face |

Como referencia adicional de la misma categoría, los modelos del propio autor Qwen3-1.7B-Thinking-Distil y Qwen3-1.7B-Coder-Distilled-SFT tienen 501 y 302 descargas respectivamente, frente a las 2.858 de Symbiotic-8B. No se dispone de benchmarks comparativos entre ninguno de ellos.

## Limitaciones y advertencias

- El modelo no está ajustado por instrucciones; las entradas de tipo chat requieren ingeniería de prompts.
- Las innovaciones arquitectónicas declaradas (procesadores simbólicos, modo Dream) carecen de código, paper publicado y evaluación, por lo que su funcionamiento efectivo no está verificado.
- La inferencia simbólica se describe como evolucionada offline y la memoria debe sembrarse activamente; sin ello, el comportamiento puede degradarse.
- El búfer de memoria de 2048 vectores puede incrementar la carga de CPU.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluación de sesgos.
- Solo soporta inglés; no hay cobertura multilingüe documentada.
- La licencia AFL-3.0 permite uso comercial con condiciones (incluye obligaciones de atribución y cláusulas de patentes); conviene revisarla antes de integrar en producción.
- El tamaño del repositorio (43,1 GB) es desproporcionado para un modelo de 8B, probablemente por duplicar pesos en safetensors y PyTorch, lo que complica la descarga y el despliegue.
- La documentación mezcla terminología técnica con conceptos teóricos no publicados, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: 0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus: Foundations and Core Theory (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
