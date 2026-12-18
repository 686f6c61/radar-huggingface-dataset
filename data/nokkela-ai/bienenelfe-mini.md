# nokkela-ai/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, la rama investigadora de Aleph Alpha GmbH. Con 11,9 mil millones de parametros totales y solo 645,8 millones activos por token, es el miembro mas pequeno de la familia Bienenelfe, disenado para investigadores que necesitan experimentar con arquitecturas MoE dispersas dentro de presupuestos de computo academicos.

El modelo comparte la arquitectura de Bienenelfe 1 a una anchura reducida (factor ~2,5) y fue preentrenado desde cero con 10 billones de tokens, seguido de 2 billones de tokens de mid-training y 100.000 millones de tokens de contexto largo. La fase de post-entrenamiento combina SFT con datos bilingues filtrados y RL sobre entornos de razonamiento, agentes e instrucciones, incluyendo destilacion on-policy desde Bienenelfe 1.1.

Su relevancia radica en que pocos modelos MoE abiertos caben en presupuestos academicos. Bienenelfe-Mini permite entrenar, ajustar y sondear un modelo disperso realista, con soporte nativo de razonamiento, tool calling y una ventana de contexto de 262.144 tokens (ampliable a 1.048.576). El autor advierte explicitamente que no esta destinado a produccion ni a integracion en sistemas de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer con 50 capas MoE) |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 645.767.424 (0,65B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576; recomendado <=262.144 en tareas complejas |
| Tipos de cuantizacion | FP8 (checkpoint principal), BF16 (ramas `rl-step2000-bf16`), GGUF (repositorio separado) |
| Idiomas soportados | Aleman, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16); GGUF disponible en repositorio aparte |
| Expertos | 384 enrutados, 6 seleccionados por token, 1 compartido |
| Atencion | 4:1 sliding-window a atencion completa |
| Metodo de entrenamiento | Muon |
| Fecha de publicacion | 12 de diciembre de 2026 |
| Knowledge cutoff | 18 de junio de 2026 (EN y DE) |

## Arquitectura y entrenamiento

Bienenelfe-Mini es un transformer MoE con 50 capas, 384 expertos enrutados (6 seleccionados por token) y 1 experto compartido. La atencion combina ventanas deslizantes con atencion completa en proporcion 4:1, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de recuperacion global. El entrenamiento emplea el optimizador Muon y sigue la receta de Bienenelfe 1 a una anchura reducida en factor ~2,5, con ajuste de learning rate y batch size.

El preentrenamiento consume 10 billones de tokens desde cero, seguido de 2 billones de mid-training y 100.000 millones de tokens de contexto largo. El post-entrenamiento usa un SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, agentes y seguimiento de instrucciones. La receta de RL es una version actualizada de Bienenelfe 1.1 a menor escala: SFT mas corto, mitad de batch size y contexto en RL, y mas pasos de RL. El computo total declarado es de 5,05 x 10^22 FLOPs para todas las fases del modelo, y 1,85 x 10^23 FLOPs incluyendo la generacion de datos sinteticos. El checkpoint `main` corresponde al paso 2.000 de RL desde Bienenelfe-Mini SFT en FP8; existen ramas intermedias cada 500 pasos en BF16 y una rama con destilacion on-policy desde Bienenelfe 1.1 (`rl-opd-step2000-fp8`).

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Modo de razonamiento (reasoning mode) activable.
- Tool calling / function calling.
- Razonamiento multi-paso y flujos agenticos.
- Generacion de codigo y asistencia tecnica.
- Recuperacion aumentada (RAG) con contexto largo de hasta 262.144 tokens recomendados.
- Capacidad multilingue limitada a aleman e ingles (no se declaran otros idiomas).
- Checkpoints intermedios de RL para estudiar la evolucion del entrenamiento.

## Casos de uso

- Investigacion academica sobre arquitecturas MoE: el modelo permite entrenar, ajustar y sondear un MoE realista con 0,65B de parametros activos, lo que cabe en presupuestos de laboratorio y facilita estudios de enrutamiento de expertos, dispersidad y eficiencia.
- Experimentos de razonamiento multi-paso: con modo de razonamiento y tool calling, sirve como proxy pequeno para evaluar tecnicas de cadena de pensamiento y agentes antes de escalar a modelos mayores.
- RAG bilingue aleman-ingles: la ventana de 262.144 tokens permite concatenar documentos extensos y evaluar estrategias de recuperacion sin truncar el contexto.
- Analisis de dinamica de RL: las ramas `rl-step*-bf16` y `rl-opd-step*-bf16` permiten estudiar la evolucion del modelo cada 500 pasos y comparar con y sin destilacion on-policy.
- Evaluacion de tool calling en entornos controlados: util como banco de pruebas para parsers, formatos de llamada a herramientas y agentes de un solo paso.
- Fine-tuning de bajo coste: al tener solo 0,65B de parametros activos, el ajuste con LoRA o QLoRA es viable en una unica GPU A100 o H100, lo que facilita experimentos de adaptacion a dominios concretos.
- Generacion de codigo en prototipos de investigacion: puede emplearse en pipelines internos de evaluacion de calidad de codigo, siempre fuera de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- FP8: los pesos requieren ~12,2 GB y una GPU con soporte nativo de FP8 (H100, B200).
- BF16: los pesos requieren ~23,8 GB y una A100.
- En GPUs sin soporte FP8 (por ejemplo A100), usar la revision `rl-step2000-bf16`.
- El modelo cabe en GPUs consumer de gama alta con cuantizacion GGUF (repositorio `Aleph-Alpha/Bienenelfe-Mini-GGUF`), aunque no se especifican requisitos exactos de VRAM para cada cuantizacion.
- Despliegue: vLLM con el plugin `aleph-alpha-inference` (paquete `pip install 'aleph-alpha-inference>=3'` o imagen `ghcr.io/aleph-alpha/aleph-alpha-inference`). Se recomienda `--kv-cache-dtype fp8` y `--reasoning-parser bienenelfe`.
- Soporte GGUF para llama.cpp/Ollama mediante el repositorio GGUF del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Como alternativas MoE de tamano similar podrian considerarse modelos como Mixtral 8x7B (46,7B totales, 12,9B activos, contexto 32K, licencia Apache 2.0) o Qwen2-MoE (14,3B totales, 2,7B activos, contexto 32K, licencia Apache 2.0), aunque no se han proporcionado resultados comparativos en la informacion disponible. Bienenelfe-Mini destaca por su contexto nativo de 262.144 tokens y su enfoque explicito en investigacion, frente al uso generalista de esas alternativas.

| Modelo | Parametros totales | Activos | Contexto | Licencia |
|---|---|---|---|---|
| Bienenelfe-Mini | 11,9B | 0,65B | 262.144 (hasta 1.048.576) | Apache 2.0 |
| Mixtral 8x7B | 46,7B | 12,9B | 32.768 | Apache 2.0 |
| Qwen2-MoE | 14,3B | 2,7B | 32.768 | Apache 2.0 |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta destinado a produccion, integracion en sistemas de IA ni despliegue de ningun tipo; su uso previsto es la investigacion.
- Solo soporta aleman e ingles; no se declaran capacidades en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la guia de uso responsable del autor (`RESPONSIBLE_USE.md`) debe consultarse antes de cualquier aplicacion.
- Requiere el plugin `aleph-alpha-inference` para servirse con vLLM; no funciona con vLLM estandar sin ese paquete.
- En GPUs sin soporte FP8 es necesario usar la revision BF16, con el doble de memoria de pesos (~23,8 GB).
- El contexto recomendado para tareas complejas es <=262.144 tokens, aunque el modelo admita hasta 1.048.576.
- Aleph Alpha es signatario del Codigo de Practica GPAI de la UE, lo que implica obligaciones de documentacion y transparencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/Bienenelfe-Mini
- Bienenelfe-Mini Base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Bienenelfe-Mini SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Bienenelfe-Mini GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Bienenelfe 1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog post: https://aleph-alpha.com/en/blog/bienenelfe-mini/
- Informe tecnico: https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf
- Repositorio de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/blob/main/RESPONSIBLE_USE.md
- Codigo de Practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Papers referenciados en metadatos: arXiv:2512.11614 y arXiv:2601.17858
