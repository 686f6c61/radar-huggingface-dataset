# sameerkharel/3D-RepairCritic-2B-RSI

## Resumen

3D-RepairCritic-2B-RSI es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario de Hugging Face sameerkharel, afinado a partir de unsloth/Qwen3.5-2B. Su proposito es actuar como critico visual de reparaciones de mallas 3D en el contexto de Blender: recibe imagenes (renders de escenas o mallas con defectos) y texto, y evalua si una reparacion geometrica es correcta, detectando tanto falsos negativos como falsos positivos. Esta disenado para ejecucion en el borde (edge-ai), con una huella cuantizada de aproximadamente 1.99 GB (1.32 GB en Q4_K_M mas 671 MB de proyector multimodal).

El modelo pertenece a una familia escalada en tres tamanos (0.8B, 2B y 4B) y representa la cuarta generacion (Gen 4) de un proceso de auto-mejora (RSI, recursive self-improvement) documentado por el autor. La contribucion tecnica mas destacable es la documentacion del fenomeno de "GRPO Zero-Advantage Collapse" observado en las generaciones 2 y 3, y su recuperacion mediante re-anclaje SFT seguido de GSPO (Group Sequence Policy Optimization) con entrenamiento estrictamente equilibrado 50/50 sobre datos con y sin imagen. Es relevante porque muestra un caso practico de RLVR (RL con recompensa verificable) aplicado a vision y a un dominio de herramientas 3D, con evaluacion sobre 280 escenas no vistas bloqueadas.

El modelo esta publicado con licencia Apache 2.0, soporta unicamente ingles y su repositorio de pesos ocupa 0.8 GB en formato safetensors. Existen variantes GGUF publicadas aparte para despliegue local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; detalles internos de atencion no disponibles |
| Parametros totales | 2B (segun denominacion del modelo y base Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (variante GGUF) y BF16 para el proyector multimodal (mmproj); pesos base en safetensors (precision no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado 3D-RepairCritic-2B-RSI-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un modelo base multimodal de ~2B parametros, y se adapta mediante un pipeline de afinado en varias fases. La model card documenta cinco generaciones: Gen 0 es el modelo base sin tocar; Gen 1 aplica SFT equilibrado de alta resolucion; Gen 2 introduce RSI-1 con GSPO, donde el autor diagnostica un colapso de ventaja nula en la rama solo-imagen (100% de falsos positivos en Img-Only pese a mejorar en Full); Gen 3 prueba un oraculo 50/50 que mantiene la rama Img-Only atrapada; y Gen 4 aplica re-anclaje SFT seguido de GSPO estrictamente equilibrado 50/50, que recupera el rendimiento en ambas condiciones.

El entrenamiento combina SFT y RL con recompensa verificable (RLVR) usando GRPO y GSPO sobre dos datasets publicados por el autor: sameerkharel/3D-RepairCritic-Dataset y sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF clasico. La innovacion tecnica documentada es metodologica: el diagnostico del zero-advantage collapse en GRPO/GSPO para tareas visuales y la receta de recuperacion mediante re-anclaje SFT mas equilibrado de datos 50/50.

## Capacidades

- Evaluacion visual de reparaciones 3D: dado un render de imagen (y opcionalmente texto adicional), el modelo emite un juicio critico sobre si la reparacion de malla o escena es correcta.
- Clasificacion binaria con deteccion de falsos positivos: el autor reporta tasas de falsos positivos explicitas por generacion (0.0% en Full, 21.4% en Img-Only en Gen 4).
- Razonamiento multimodal image-text-to-text: procesa pares imagen-texto en modo conversacional.
- Evaluacion en dos regimenes: imagen sola (Img-Only) y contexto completo (Full), con rendimiento diferenciado documentado.
- Soporte para escenas de malla real y de tela (Real+Cloth) y para el conjunto de evaluacion Proc 200.
- Integracion con Blender mediante el servidor MCP 3d-critic-mcp publicado en GitHub.
- Capacidades de tool calling, agentes multi-paso, matemunas o thinking mode: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Validacion automatica de reparaciones de mallas en pipelines de Blender: el modelo recibe renders de la malla antes y despues de una reparacion y emite un juicio critico; el servidor MCP 3d-critic-mcp permite conectarlo directamente a flujos de trabajo de Blender para aceptar o rechazar reparaciones sin revision manual.
- Control de calidad en produccion de activos 3D: como critico binario con 0.0% de falsos positivos en regimen Full (92.1% de acierto en Real+Cloth Full), puede filtrar automaticamente reparaciones defectuosas antes de publicar assets en un catalogo.
- Agente de auto-correccion en bucle: al ejecutarse en el borde con ~1.99 GB de huella (Q4 + mmproj), puede desplegarse junto a un pipeline local que itera reparacion-critica-reparacion hasta que el critico valida la malla.
- Evaluacion comparativa de herramientas de reparacion 3D: el modelo sirve como juez para comparar algoritmos de limpieza de geometria sobre las 280 escenas no vistas del banco de evaluacion del autor.
- Investigacion en RLVR multimodal: el modelo y su documentacion de Gen 0 a Gen 4 constituyen un caso reproducible de colapso de ventaja nula en GRPO/GSPO y su recuperacion, util para investigadores que entrenan criticos visuales con recompensas verificables.
- Despliegue en dispositivos sin GPU: la variante 0.8B (702 MB) y la 2B cuantizada a Q4_K_M (1.32 GB + 671 MB mmproj) permiten ejecucion en CPU mediante llama-server, adecuada para estaciones de trabajo locales de artistas 3D.
- Docencia y formacion en herramientas 3D: como critico local en ingles, puede integrarse en entornos educativos para dar retroalimentacion inmediata sobre ejercicios de modelado y reparacion de mallas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 280 escenas no vistas bloqueadas (n = 280). Las columnas indican el regimen de entrada (solo imagen o contexto completo) y la tasa de falsos positivos entre parentesis.

| Generacion | Real+Cloth Img-Only | Real+Cloth Full | Proc 200 Img-Only | Proc 200 Full |
|---|---|---|---|---|
| Gen 0: Qwen3.5-2B sin tocar | 26.2% (21.4% FP) | 6.2% (28.6% FP) | 19.4% (20.0% FP) | 24.3% (37.8% FP) |
| Gen 1: SFT equilibrado alta resolucion | 38.8% (0.0% FP) | 88.3% (0.0% FP) | 42.2% (0.0% FP) | 83.7% (0.0% FP) |
| Gen 2: RSI-1 GSPO | 49.2% (100.0% FP) | 98.3% (0.0% FP) | 63.5% (100.0% FP) | 89.8% (0.0% FP) |
| Gen 3: RSI-2 50/50 Oracle | 50.0% (100.0% FP) | 95.8% (0.0% FP) | 64.0% (100.0% FP) | 90.3% (0.0% FP) |
| Gen 4 final: SFT re-anclaje + GSPO 50/50 | 68.8% (21.4% FP) | 92.1% (0.0% FP) | 79.0% (4.4% FP) | 87.1% (0.0% FP) |

Comparativa de la familia completa (mismo conjunto de n = 280):

| Modelo | Huella (Q4 + mmproj) | Real+Cloth Img-Only | Real+Cloth Full | Proc 200 Img-Only | Proc 200 Full |
|---|---|---|---|---|---|
| 3D-RepairCritic-0.8B-RSI | 702 MB (CPU edge) | 67.5% | 93.8% | 64.3% | 77.2% |
| 3D-RepairCritic-2B-RSI | 1.99 GB (1.32 GB Q4 + 671 MB mmproj) | 68.8% | 92.1% | 79.0% | 87.1% |
| 3D-RepairCritic-4B-v2.0-GSPO | 3.50 GB | 97.5% | 100.0% | 94.2% | 98.2% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); los unicos datos son los de la evaluacion especifica de dominio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.32 GB en Q4_K_M mas 671 MB del proyector multimodal BF16 (~1.99 GB en total) para la variante GGUF; Q8_0 requerira algo mas; pesos safetensors del repo principal ocupan 0.8 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada; con ~2 GB de huella, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060 o superiores) tendria margen sobrado para la variante Q4_K_M.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M y tambien en CPU de forma realista, dado que la familia se comercializa como edge-ai y la variante 0.8B se etiqueta explicitamente para CPU.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado: `llama-server -hf sameerkharel/3D-RepairCritic-2B-RSI-GGUF:Q4_K_M --port 8080`); integracion con Blender via el servidor MCP 3d-critic-mcp del autor. No se documentan en la informacion disponible soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Real+Cloth Full / Proc 200 Full) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-2B-RSI (este) | 2B | no disponible | 92.1% / 87.1% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| 3D-RepairCritic-0.8B-RSI | 0.8B | no disponible | 93.8% / 77.2% | Apache 2.0 | Hugging Face (702 MB) |
| 3D-RepairCritic-4B-v2.0-GSPO | 4B | no disponible | 100.0% / 98.2% | Apache 2.0 | Hugging Face (3.5 GB) |
| Qwen3.5-2B (base, Gen 0) | 2B | no disponible | 6.2% / 24.3% | Apache 2.0 (heredada) | Hugging Face (unsloth/Qwen3.5-2B) |

No se dispone de informacion sobre otros modelos comparables de critica visual de reparaciones 3D en la documentacion consultada; la comparativa se limita a los miembros de la propia familia y al modelo base.

## Limitaciones y advertencias

- Dominio altamente especifico: el modelo esta afinado para criticar reparaciones de mallas 3D y escenas de Blender; su comportamiento fuera de ese dominio no esta documentado.
- Solo ingles: la model card declara unicamente el idioma en; no hay soporte multilingue.
- Sensibilidad al regimen de entrada: en Gen 4 la rama Img-Only muestra un 21.4% de falsos positivos en Real+Cloth y un 4.4% en Proc 200, frente a 0.0% en regimen Full; el rendimiento depende de proporcionar el contexto textual completo.
- Dependencia de un proyector multimodal de 671 MB en BF16 que debe cargarse junto a los pesos cuantizados; la huella total (~1.99 GB) es mayor que la del solo modelo en Q4.
- Rendimiento inferior al miembro 4B de la familia en todas las metricas (97.5-100% frente a 68.8-92.1%), lo que puede ser relevante si se busca maxima precision.
- Riesgo de alucinacion y sesgos: no documentados por el autor; como critico binario de vision, los falsos positivos y negativos observados en las tablas son el principal caveat de produccion.
- Modelo reciente y con cero descargas en el momento de la consulta (1 like): poca validacion externa independiente de los resultados publicados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni procedimientos de evaluacion fuera de las 280 escenas del autor.

## Enlaces

- Repositorio principal: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI
- Variante GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI-GGUF
- Miembro 0.8B: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- Miembro 4B: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Codigo (MCP y scripts de evaluacion): https://github.com/sameerkharel/3d-repair-critic
- Dataset de entrenamiento: sameerkharel/3D-RepairCritic-Dataset (Hugging Face)
- Dataset de mallas reales y tela: sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset (Hugging Face)
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
