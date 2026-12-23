# zoecitron/OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178

## Resumen

OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178 es un adaptador LoRA sobre el modelo fundacional OpenWAM-Alpha-Pretrain-Foundation-Model, desarrollado por el usuario zoecitron y publicado bajo el paraguas del proyecto OpenWAM (world-action model para robotica). El modelo esta disenado para la evaluacion sim2real (transferencia simulacion-a-realidad) de tareas de manipulacion sobre el brazo robotico ARX-X5, cubriendo un conjunto de cinco tareas. Se enmarca en la categoria de world-action models, una linea de investigacion que combina modelado del mundo con prediccion de acciones para control robotico.

El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. Los idiomas declarados son chino (zh) e ingles (en). La informacion publica disponible es escasa: no se detallan el numero de parametros, la longitud de contexto ni los datos de entrenamiento, por lo que muchos campos de esta ficha se marcan como no disponibles.

Su relevancia radica en que documenta un pipeline completo de adaptacion LoRA con Flow-GRPO (una variante de optimizacion por politica para modelos generativos de flujo) aplicado a un modelo fundacional de robotica, un enfoque emergente para reducir la brecha sim2real en manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (adaptador LoRA sobre OpenWAM-Alpha-Pretrain-Foundation-Model); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 1,5 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) montado sobre el checkpoint base OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model. Los tags indican el uso de Flow-GRPO, una tecnica de optimizacion por politica disenada para modelos generativos basados en flujo, y la inclusion de etapas sim2real y real2sim, lo que sugiere un ciclo de entrenamiento que alterna datos simulados y reales para mejorar la transferencia al robot fisico ARX-X5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de las mencionadas en los tags. El nombre del checkpoint (5Task-Sim2Real-Eval-r178) indica que corresponde a una evaluacion de cinco tareas y a la iteracion o revision 178 del proceso de entrenamiento.

## Capacidades

- Control robotico de manipulacion sobre el brazo ARX-X5 en cinco tareas especificas (no se detallan cuales).
- Evaluacion sim2real: el modelo esta orientado a medir y facilitar la transferencia de politicas entrenadas en simulacion al entorno real.
- World-action modeling: combinacion de prediccion del estado del mundo con generacion de acciones.
- Adaptacion eficiente mediante LoRA, lo que permite ajustar el modelo fundacional con un coste computacional reducido.
- Soporte multilingue limitado a chino e ingles en la documentacion y prompts.
- No se ha confirmado soporte de tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido.

## Casos de uso

- Evaluacion de transferencia sim2real en manipulacion: el checkpoint sirve para medir el exito de politicas entrenadas en simulacion al ejecutarse sobre el ARX-X5 real, comparando la revision r178 con iteraciones anteriores.
- Ajuste fino de politicas roboticas con LoRA: al ser un adaptador, permite adaptar el modelo fundacional OpenWAM-Alpha a nuevas tareas o morfologias sin reentrenar el modelo completo.
- Investigacion en world-action models: util como referencia reproducible para estudiar el efecto de Flow-GRPO en la calidad de las acciones generadas.
- Desarrollo de pipelines real2sim: los tags indican uso en real2sim, por lo que el modelo puede emplearse para generar datos sinteticos a partir de demostraciones reales.
- Benchmarking interno de brazos ARX-X5: permite comparar configuraciones de control y variantes de entrenamiento sobre un conjunto fijo de cinco tareas.
- Prototipado en laboratorio de robotica: adecuado para equipos que ya dispongan de un ARX-X5 y quieran validar rapidamente un adaptador preentrenado antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,5 GB, lo que sugiere que el adaptador y los artefactos asociados son ligeros, pero el modelo base sobre el que se monta no esta cuantificado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base OpenWAM-Alpha, cuyos requisitos no se detallan.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion). La libreria declarada es `openwam`, lo que implica un runtime propio del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria (world-action models para robotica). Los campos de parametros, contexto y rendimiento del modelo no estan publicados, y no se han identificado en la informacion proporcionada modelos comparables con metricas verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178 | No disponible | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de robotica especializado en un brazo concreto (ARX-X5), su generalizacion a otras morfologias no esta documentada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero si existe riesgo de predicciones de accion erroneas en entornos fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no hay informacion sobre longitud de contexto ni sobre el formato de prompts aceptado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es gated y requiere aceptar condiciones adicionales en Hugging Face, que pueden imponer restricciones no reflejadas en la licencia.
- Caveats para produccion: el checkpoint esta etiquetado como Eval (evaluacion) y corresponde a una revision concreta (r178), por lo que no debe asumirse como version estable para despliegue. La ausencia de benchmarks publicados impide validar su rendimiento antes de integrarlo.
- Dependencia del modelo base: el adaptador LoRA requiere cargar OpenWAM-Alpha-Pretrain-Foundation-Model, cuyos requisitos y licencia deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/zoecitron/OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
