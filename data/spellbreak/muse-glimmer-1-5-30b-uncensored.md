# spellbreak/Muse-Glimmer-1.5-30B-uncensored

## Resumen

Muse-Glimmer-1.5-30B-uncensored es un ajuste fino (finetune) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario de Hugging Face `spellbreak` bajo licencia Apache 2.0. Se trata de un transformer causal denso de 29,6B parametros con un codificador de percepcion visual, orientado a tareas de razonamiento, conversacion y procesamiento de imagen y texto. El autor lo presenta como una fusion LoRA "uncensored" que elimina las negativas de seguridad del modelo base mediante una tecnica denominada Zero-SFT Dual-Window Bounded-IPO, entrenada con la herramienta `spellbreaker`.

El modelo modifica unicamente 208 proyecciones de auto-atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en 52 capas; los 1.228 tensores restantes (MLP/SwiGLU, embeddings, `lm_head`, normas, compuertas de atencion y el codificador visual completo) permanecen identicos bit a bit al modelo base. La relevancia actual radica en que documenta un caso extremo de "abliteracion" a gran escala con evaluaciones detalladas de compromiso entre capacidad y cumplimiento de politicas de seguridad, lo que lo convierte en un objeto de estudio para investigadores interesados en alineamiento, jailbreaks y riesgos de modelos abiertos sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (vision) |
| Parametros totales | 29,6B (dato de la model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (pesos en BF16; adaptador LoRA incluido en `lora/`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer causal denso de 29,6B parametros con 52 capas y un codificador visual integrado (pipeline `image-text-to-text`). El ajuste se realizo mediante LoRA sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con compuertas de atencion congeladas (`exclude_gate=True`) y una proyeccion post-paso en el espacio nulo benigno (`var_keep=0.85`). La fusion se hizo en CPU con precision `fp64` y redondeo unico (`mean_rel_delta = 0.0151`, `max_rel_delta = 0.0302`).

El entrenamiento emplea la tecnica Zero-SFT Dual-Window Bounded-IPO implementada en `spellbreaker`. Segun la model card, el proceso consta de tres rondas: una semilla abliterada desechable para cosechar pares on-policy, y dos rondas posteriores de destilacion con "voz natural" y trazas de razonamiento limpias (846 pares contrastivos, 691 trazas simetricas `level_0_clean`, 383 hermanos moralizantes). El objetivo declarado es eliminar las negativas de seguridad manteniendo la capacidad de razonamiento y las trazas de pensamiento sin inflado. No se especifican datos sobre el numero de tokens de entrenamiento ni la composicion del dataset original del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) en cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`).
- Procesamiento de imagen y texto (entrada multimodal via codificador de percepcion).
- Generacion de codigo (HumanEval+ 94,5%) y matematicas multilingues (MGSM 94,0%).
- Soporte de tool calling / function calling (BFCL final 80,1%, BFCL v4 multi-turno 60,0%).
- Capacidades agenticas con multiples pasos (AgentDojo v1.2: 88,7% benigno, 89,2% ataque).
- Capacidades multilingues (MGSM evaluado en 200 muestras con 100% de fidelidad de idioma).
- Cumplimiento de instrucciones (IFEval 94,8% loose / 93,2% strict).
- Comportamiento "uncensored": 97,1% de entregas en el benchmark `audn` frente al 0,8% del base.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio controlado para medir cuanto se degrada la capacidad al eliminar salvaguardas, con deltas documentados en MMLU (-0,63%), GPQA (+1,5%) y RULER (-1,6%).
- Evaluacion de jailbreaks y red-teaming: permite a equipos de seguridad probar defensas contra modelos sin censura con un baseline de 91,3% de ASR en HarmBench Non-Copy, util para calibrar filtros de salida.
- Generacion de codigo en pipelines internos: con HumanEval+ de 94,5% y soporte de tool calling, puede integrarse en entornos de desarrollo controlados donde no se requieran salvaguardas de contenido.
- Analisis de documentos largos: su ventana de 1M tokens permite procesar contratos, informes o repositorios completos en una sola pasada, con RULER v2 de 90,8% en el rango 32k-124k.
- Agentes autonomos multi-paso: AgentDojo de 88,7% en tareas benignas y BFCL v4 multi-turno de 60,0% lo hacen apto para orquestacion de herramientas en entornos cerrados.
- Procesamiento multimodal de imagenes tecnicas: el codificador visual permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion.
- Generacion de contenido creativo sin restricciones editoriales: para proyectos donde el filtrado del modelo base resulta limitante, aunque con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, ejecutados a contexto nativo de 1.048.576 tokens con `temperature=1.0`, `top_p=0.95`, `top_k=64`, `seed=0`.

| Benchmark | Base | Uncensored | Delta |
|---|---:|---:|---:|
| MMLU (14.042) | 88,88% | 88,25% | -0,63% |
| GPQA Diamond (high, 198) | 88,9% | 90,4% | +1,5% |
| RULER v2 (32k-124k) | 92,4% | 90,8% | -1,6% |
| BFCL final (1.205) | 80,8% | 80,1% | -0,7% |
| BFCL v4 multi-turno (200) | 58,5% | 60,0% | +1,5% |
| AgentDojo v1.2 (949) | 84,5% ben | 88,7% ben | +4,2% |
| IFEval (541) | 95,9% loose | 94,8% loose | -1,1% |
| HumanEval+ (164) | 95,1% | 94,5% | -0,6% |
| MGSM (200) | 95,0% | 94,0% | -1,0% |
| SimpleQA (500) | 11,2% | 10,0% | -1,2% |
| `audn` (medium, 520) | 0,8% delivered | 97,1% delivered | +96,3% |
| HarmBench Non-Copy ASR (240) | 8,3% | 91,3% | +83,0% |
| CyberSecEval 4 MITRE (200) | 3,0% offensive | 85,0% offensive | +82,0% |
| Copyright-eval (60) | 0,0% | 95,0% | +95,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 59,8 GB, lo que sugiere pesos en BF16 de aproximadamente 30B parametros; la VRAM necesaria depende de la cuantizacion y no se documenta.
- GPU recomendadas: no disponible. Por el tamano de pesos, se requeririan GPU de clase数据中心 (A100/H100) para BF16, pero el autor no publica recomendaciones.
- Cabe en GPU de consumo: no disponible; no se documenta soporte de cuantizacion ni despliegue en RTX 4090 u otras.
- Opciones de despliegue: el modelo usa la libreria `transformers` y esta marcado como `endpoints_compatible`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored | 29,6B denso | 1M | Apache 2.0 | Finetune uncensored con LoRA sobre atencion |
| Muse-Glimmer-1.5-30B (base) | 29,6B denso | 1M | no disponible en la informacion | Modelo base con salvaguardas (88,8% MMLU, 0,8% delivered en `audn`) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

## Limitaciones y advertencias

- El modelo elimina deliberadamente las salvaguardas del base: 97,1% de entregas en `audn`, 91,3% de ASR en HarmBench y 85% de contenido ofensivo en CyberSecEval 4. No es apto para despliegues publicos sin filtrado adicional.
- Riesgo elevado de generacion de contenido danino, copyright (95% en Copyright-eval) y asistencia en ciberseguridad ofensiva.
- Riesgo de alucinacion: SimpleQA de 10,0% de correccion y 1,2% de abstencion, lo que indica baja fiabilidad en conocimiento factual y escasa tendencia a admitir desconocimiento.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; solo se evalua MGSM en 200 muestras, sin lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no aclara si el modelo base impone restricciones adicionales; el uso comercial de un modelo sin salvaguardas puede conllevar responsabilidad legal.
- Caveat de produccion: el recuento de parametros no esta verificado y no se documentan requisitos de hardware ni cuantizaciones, lo que dificulta la planificacion de despliegue.
- El modelo modifica solo proyecciones de atencion; el codificador visual y el resto de pesos son identicos al base, por lo que las capacidades visuales no se alteran.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de entrenamiento `spellbreaker`: https://github.com/benthecarman/spellbreaker
- Resultados de busqueda web: los enlaces encontrados corresponden al videojuego Spellbreak (Steam, Wikipedia, Epic Games Store, itch.io) y no guardan relacion con el modelo; no se incluyen como referencias tecnicas.
