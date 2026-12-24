# Yuyyxin/Llama-3-8B-Magpie-Experiments-Backup

## Resumen

Repositorio de archivo de experimentos de investigación construido sobre el modelo Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (una variante de Llama 3 de 8B ajustada con datos Magpie). No es un modelo autocontenido: el 21,9 GB del repositorio contiene múltiples adaptadores LoRA PEFT, snapshots incrementales, blobs comprimidos, herramientas de recuperación, scripts y registros de评测 por experimento, con el objetivo declarado de reproducibilidad de investigación.

Su relevancia es acotada al ámbito de reproducibilidad: permite reconstruir los checkpoints SFT (pasos 100, 200 y 300), los adaptadores GRPO, las variantes "robust SFT" (ordinary/perturbed) y el snapshot B200 de Alpaca100 de una serie de experimentos de alineamiento/comparación. El autor advierte explícitamente que el directorio raíz no puede cargarse directamente como un único modelo y que deben seguirse los procedimientos de verificación (SHA-256) y referencia fija al commit del modelo base.

Para evaluación práctica, el modelo relevante es el base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revisión f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3), de arquitectura Llama 3 de 8B parámetros y licencia Llama 3 Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (base: Magpie-Align/Llama-3-8B-Magpie-Align-v0.1); este repo contiene adaptadores PEFT/LoRA e incrementos, no un modelo activo |
| Parametros totales | 8B (modelo base); el repo contiene adaptadores y snapshots sobre esa base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3 8B; no se detalla) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se enumeran versiones GGUF/GPTQ/AWQ) |
| Idiomas soportados | No disponibles (no declarados; base Llama 3 8B) |
| Licencia | llama3 (Meta Llama 3 Community License) y uso sujeto a la política de uso de Llama 3 |
| Formato de pesos | safetensors (fragmentos shard), configuración y tokenizador; LoRA en PEFT; blobs comprimidos con zstd para Full SFT recovery |

## Arquitectura y entrenamiento

El repositorio empaqueta los artefactos de varios experimentos sobre un旧的 Magpie-Align Llama-3-8B. Incluye: tres LoRA Matched SFT en los pasos 100/200/300; un LoRA GRPO en el paso 200 (con trainer_state.json) para reconstruir B200; un adaptador independiente para un experimento de intervención/机制; dos incrementos "anchor" (ordinary y perturbado) sobre el Full SFT paso 200, de 17 shards cada uno; y un snapshot de 60 muestras (17 shards) del merged B200 en Alpaca100. El proceso de Full SFT se reconstruye a partir de 122 bloques comprimidos y 114 marcadores vacíos `.interleaved`, mediante un decodificador CPU en streaming con Python 3.12, NumPy y zstandard.

No se proporcionan en la información disponible detalles sobre el dataset de Magpie-Align (`Magpie-Align/Llama-3-8B-Magpie-Align-v0.1`), el número de tokens de entrenamiento, técnicas de alineamiento (RLHF/DPO) ni innovaciones de atención o decodificación. El propio repositorio aclara que no incluye optimizador ni estado completo de entrenamiento y que no garantiza reanudación exacta desde checkpoint. La reconstrucción B200 requiere CUDA, suficiente VRAM para un 8B en BF16 y ~47 GiB de espacio libre antes de fusionar.

## Capacidades

Las capacidades del modelo base no están documentadas en el repositorio más allá de heredar las de Llama 3 8B (generación de texto, razonamiento, código, matemáticas), sin evidencia experimental detallada:

- Generación de texto y razonamiento autogresivo (heredado de Llama 3 8B).
- Code generation y matemáticas (heredado; sin benchmarks en el repo).
- Adaptadores experimental: LoRA para SFT emparejado, GRPO, intervención y robustez (ordinary/perturbed).
- Reproducibilidad: scripts de verificación SHA-256, descompresión, fusión B200 y restauración de incrementos.
- Tool calling / function calling: no documentado específicamente.
- Agentes y multi-step reasoning: no documentado específicamente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de alineamiento: cargando la base fijada y un adaptador LoRA concreto (matched SFT paso 100/200/300 o GRPO 200) se reproduce un checkpoint experimental para comparación de métodos.
- Continuación de investigación sobre Magpie-Align: como punto de partida para nuevos experimentos LoRA/GRPO sobre la misma base, usando los scripts y checksums.
- Auditoría de resultados: los `records/` contienen métricas, selecciones y registros por pregunta de cada experimento, útiles para analizar sensibilidad a perturbaciones (robust SFT).
- Estudio de robustez (attack/perturbation): la variante "perturbed" frente a "ordinary" permite medir el efecto de datos perturbados en SFT.
- Validación de protocolo de recuperación: los formatos comprimidos con `.interleaved` y decodificador streaming sirven de ejemplo para archivar y verificar checkpoints de bajo coste.
- Benchmark de métodos de post-entrenamiento: comparación entre SFT matched, Full SFT pasos 100/200/300 y GRPO en Alpaca100 (snapshot 60 muestras).
- Análisis forense de entrenamiento: los manifiestos, SHA-256 y metadata permiten auditar los pasos de entrenamiento y la integridad de los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio alude a experimental metrics en `records/`, pero no se incluyen valores numéricos en la documentación proporcionada.

## Requisitos de hardware

- VRAM para inferencia: ~16 GiB en BF16 para un 8B (base); en 4-bit (no disponible) típicamente ~6-8 GiB, no confirmado para este modelo.
- GPU recomendadas: A100/H100 para fusión B200 (requiere CUDA y ~47 GiB libres); inferencia práctica en A10G/L4/RTX 4090 (24 GiB) como mínimo para BF16, según cuantización.
- Consumer GPUs: cabe en RTX 4090 (24 GiB) en BF16 a contexto moderado; en GPUs de 12-16 GiB requiere cuantización (no distribuida).
- Almaceamiento: ~36 GiB para el repo + modelo base; ~45 GiB adicionales para las tres variantes Full SFT; ~15 GiB por incremento expandido; ≥46 GiB si se restauran las tres.
- Despliegue: PEFT + transformers; scripts locales de recuperación (`recovery/`), vLLM/llama.cpp/Ollama/TGI no están documentados explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8B (no MoE) | licencia no detallada (adelante: permitida para derivados; verificar) | no disponible (base Llama 3 8B) | no disponible | Público en HF |
| Meta-Llama-3.1-8B-Instruct | 8B | Llama 3.1 Community License | 8k (Llama 3.0) / 128k (3.1, no disponible en esta ficha) | no disponible | Público en HF |
| Yuyyxin/Llama-3-8B-Magpie-Experiments-Backup | 8B + adaptadores LoRA | llama3 | no disponible | no disponible | Público en HF (0 descargas, 0 likes) |

## Limitaciones y advertencias

- No es un modelo cargable directo: el directorio raíz no funciona como modelo único; requiere la base fijada en la revisión `f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3` y, para cada experimento, el adaptador/ruta indicada.
- Licencia Llama 3 Community: restricciones de uso comercial y sujeción a la política de uso de Llama 3; los datos de terceros y software遵循 sus propias licencias.
- Repositorio con 0 descargas/0 likes y creado en 2026-12-24: no hay evidencia de uso en producción.
- Sin benchmarks numéricos publicados en la información disponible; no se debe asumir calidad.
- Riesgo de alucinación heredado del modelo base Llama 3 8B, no mitigado por estos adaptadores.
- Los records han sido desensibilizados (contactos, direcciones, posibles credenciales enmascaradas); algunos hashes de datos por pregunta no pueden reproducirse.
- El repo no incluye optimizador ni estado de entrenamiento completo; no garantiza reanudación exacta desde checkpoint.
- El proceso de fusión B200 requiere CUDA, espacio (~47 GiB) y versiones específicas de torch/transformers/accelerate/safetensors (ver `environment/sft-versions.json`); la verificación de hash es obligatoria.
- Limitaciones de idioma y contexto del base: no documentadas aquí; consultar la model card de Magpie-Align.
- Potencial de safety: el repo incluye evaluaciones de seguridad con posibles textos sensibles o salidas inseguras.

## Enlaces

- Repositorio: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-Experiments-Backup
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Política de uso Llama 3: https://llama.meta.com/llama3/use-policy/
- Licencia (LICENSE en el repo)
