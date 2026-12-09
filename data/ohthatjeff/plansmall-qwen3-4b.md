# ohthatjeff/plansmall-qwen3-4b

## Resumen

PlanSmall es un modelo de planificación de tareas para robótica de sobremesa (tabletop) construido a partir de Qwen3-4B-Instruct-2507 mediante un proceso de ajuste fino supervisado (SFT) seguido de 14 rondas de GRPO offline. Dado un escenario descrito en texto y una instrucción en lenguaje natural, el modelo genera un plan en JSON compuesto por primitivas robóticas concretas (`move_to`, `open`, `close`, `grasp`, `place`, `push`) que un simulador simbólico valida. Lo desarrolla el usuario ohthatjeff y se publica bajo licencia Apache 2.0.

El modelo resuelve un problema muy específico: convertir instrucciones ambiguas en lenguaje natural sobre una mesa con objetos (cubos, cilindros, cuencos y cajones distribuidos en cuatro regiones) en secuencias de acciones ejecutables y legales. La relevancia radica en que demuestra que un modelo de 4.022 millones de parámetros, ajustado con un bucle de RL verificado por simulador, puede superar ampliamente a su base instruct en esta tarea: la tasa de éxito pasa de 0,241 a 0,841 en el conjunto de test fijo.

Arquitectura transformer decoder-only heredada de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales y pesos en bf16 (checkpoint fusionado completo, no un adaptador LoRA). El contexto máximo no se detalla en la información disponible. Es un modelo de nicho, pensado para investigación en planificación robótica simbólica y no para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste SFT + GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (entrenado principalmente en inglés para instrucciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros. El ajuste se realizó en dos fases. La primera fue un SFT con LoRA de rango 64 sobre 5.000 escenas con planes óptimos generados por el planificador A* del simulador (2.000 fáciles y 3.000 medias); 1.684 de esas instrucciones fueron parafraseadas con meta-llama/llama-3.3-70b-instruct y se conservaron solo si qwen/qwen-2.5-72b-instruct recuperaba el mismo objetivo. Se añadieron 500 filas de seguimiento de instrucciones generales de allenai/tulu-3-sft-personas-instruction-following. Se entrenaron 2 épocas con semilla 0.

La segunda fase aplicó GRPO offline iterado mediante el framework Halo (`grpo/offline`). En cada ronda se muestrean 8 planes para cada una de 256 escenas nuevas, se puntúan con el simulador, se entrena un LoRA nuevo con divergencia KL respecto a la política de esa ronda y se fusiona. Se completaron 14 rondas sobre un currículo de dificultad media a alta. La recompensa combina éxito, penalización por acciones extra (0,15), acciones ilegales (0,5), planes no parseables (1,0) y la puntuación de política de White Circle (0,25). El resultado es un checkpoint fusionado en bf16, no un adaptador.

## Capacidades

- Generación de planes robóticos en JSON con seis primitivas: `move_to`, `open`, `close`, `grasp`, `place`, `push`.
- Interpretación de descripciones textuales de escenas de sobremesa con cuatro regiones, cubos, cilindros, cuencos y cajones.
- Seguimiento de instrucciones en lenguaje natural para transformar objetivos en secuencias de acciones.
- Razonamiento de planificación de múltiples pasos verificado por simulador simbólico.
- Alta tasa de parseo del JSON de salida (0,999 en test).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el entrenamiento se realizó con instrucciones en inglés.

## Casos de uso

- Investigación en planificación robótica simbólica: sirve como referencia reproducible para comparar SFT frente a RL verificado por simulador en dominios de manipulación de sobremesa.
- Generación de datos sintéticos de planes: el modelo puede producir planes candidatos que luego se filtran con el simulador para ampliar datasets de entrenamiento de otros planificadores.
- Evaluación de frameworks de RL: al publicar receta (`training/reproduce_final.sh`) y configuraciones (`sft.yaml`, `grpo_v3.yaml`, `grpo_v4.yaml`), permite reproducir el bucle GRPO con Halo en otras tareas.
- Prototipado de interfaces lenguaje-a-acción: integrado en un pipeline que recibe `Scene.to_prompt()` y ejecuta el JSON resultante en un simulador o entorno controlado.
- Benchmark de robustez ante generalización composicional: el split heldout (pares color-tipo y plantillas de instrucción no vistos) mide la capacidad de generalizar fuera de la distribución de entrenamiento.
- Estudio de eficiencia de tokens: con 88,4 tokens por plan frente a 135,9 del base, resulta útil para analizar el coste de inferencia en planificadores compactos.

## Benchmarks y rendimiento

Conjunto de test fijo de 2.000 escenas generadas proceduralmente (500 fáciles, 500 medias, 500 difíciles y 500 heldout), 3 semillas de muestreo, temperatura 0,7 y top_p 0,95.

| Modelo | Éxito | Difícil | Heldout | Tasa de ilegales | Acciones / óptimo | Tokens por plan | Tasa de parseo |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 0,241 | 0,006 | 0,008 | 0,650 | 2,006 | 135,9 | 0,991 |
| Solo SFT | 0,546 | 0,341 | 0,161 | 0,398 | 1,047 | 76,6 | 0,998 |
| PlanSmall (este modelo) | 0,841 | 0,832 | 0,557 | 0,120 | 1,102 | 88,4 | 0,999 |

En 2.000 escenas nuevas (semillas desde 2.000.000): base 0,233, SFT 0,546, PlanSmall 0,847 de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB.
- En cuantización de 8 bits cabría en GPUs consumer de 8 GB; en 4 bits, en torno a 3-4 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100. Cabe en GPUs consumer de gama alta (RTX 4090, 3090, 4080) en bf16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles. El modelo genera planes cortos (88,4 tokens de media), lo que reduce el coste por petición frente al base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlanSmall (este modelo) | 4.022 M | no disponible | 0,841 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 0,241 | Apache 2.0 | Hugging Face |
| Solo SFT (etapa intermedia) | 4.022 M | no disponible | 0,546 | Apache 2.0 | no publicado como checkpoint independiente |

No se dispone de información sobre otros planificadores robóticos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio restringido exclusivamente al simulador simbólico `tabletop_sim`: cuatro regiones, cubos, cilindros, cuencos y cajones, y seis primitivas. No está probado en robots reales ni en otros dominios de planificación.
- Los planes son aproximadamente un 10 % más largos que el óptimo en escenas resueltas y un 7 % más largos que los del modelo SFT en escenas que ambos resuelven; tiende a usar `grasp` y `place` donde bastaría un `push`.
- El éxito en heldout es de 0,557: las escenas con pares de objetos y formulaciones de instrucción no vistos siguen siendo difíciles.
- Riesgo de alucinación de objetos o acciones inexistentes en la escena, aunque la tasa de planes ilegales es baja (0,120).
- Idiomas soportados no documentados; el entrenamiento se hizo con instrucciones en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación en planificación; no se ha validado en producción robótica real.
- La model card se describe como borrador y los autores indican que la finalizarán; parte de la información puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohthatjeff/plansmall-qwen3-4b
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
