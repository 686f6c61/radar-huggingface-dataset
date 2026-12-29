# nickzltk/barlo-client-community

## Resumen

El repositorio `nickzltk/barlo-client-community` no contiene un modelo de lenguaje, sino un paquete de conversiones de dos modelos de politicas de refuerzo para el juego de cartas Balatro, empaquetados para su uso con el cliente [Barlo Client](https://github.com/nickzltk/barlo-client). El autor del repositorio, `nickzltk`, no ha entrenado los modelos: se limita a redistribuir en formato safetensors dos checkpoints de terceros, AnteZero-16M (de happyPydog) y AnteZero v0.2.0 (de namecallfilter), con sus ficheros de configuracion `model.json` y sus contratos de observacion/accion asociados.

Los dos modelos son redes de tipo transformer disenadas para jugar partidas de Balatro a partir de una representacion del estado del juego, con cabezas de politica y de valor. AnteZero v0.2.0 tiene 6.319.210 parametros (d_model=256, 6 capas, 8 cabezas) y AnteZero-16M tiene d_model=384, 8 capas y 12 cabezas, con archivo `model.pt` de 65,8 MB. El repositorio completo ocupa 0,2 GB. Su relevancia es acotada: es util solo para quien quiera ejecutar los modelos en Barlo Client, no para tareas generales de IA.

Es importante senalar que este repositorio no es un modelo fundacional, no tiene licencia de pesos declarada y no incluye informacion sobre idiomas, contexto conversacional ni cuantizacion. La ficha siguiente documenta lo que existe y marca explicitamente todo lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer especifico de politica para Balatro (dos variantes): AnteZero-16M con d_model=384, 8 capas, 12 cabezas, embeddings de mazo (deck) y apuesta (stake), cabeza de valor HL-Gauss de 64 bins sobre [-2, 78]; AnteZero v0.2.0 con transformer de tokens de entidad, d_model=256, 6 capas, 8 cabezas, ff_mult=4, tabla de efectos aprendida (fx), cabezas factorizadas op/carta/destino y cabeza de valor escalar |
| Parametros totales | AnteZero v0.2.0: 6.319.210 parametros (135 tensores); AnteZero-16M: no disponible (checkpoint original de 65.796.787 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; el contexto es la observacion del estado del juego) |
| Tipos de cuantizacion | no disponible; los pesos convertidos estan en float32 y no se documenta cuantizacion |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Pesos: no disponible. El software upstream AnteZero (namecallfilter/antezero) es MIT (Copyright (c) 2026 namecallfilter). El autor indica que la pagina original de AnteZero-16M no declaraba licencia de pesos en el momento de la conversion |
| Formato de pesos | safetensors (`model.safetensors`) junto con `model.json`, convertible desde el `model.pt` original en PyTorch; contratos `barlo-safetensors-v2` y `barlo-safetensors-v4` |

## Arquitectura y entrenamiento

Ambos modelos son politicas de aprendizaje por refuerzo para Balatro. La arquitectura sigue el marco upstream [namecallfilter/antezero](https://github.com/namecallfilter/antezero): un transformer que consume tokens de entidad derivados del estado del juego (cartas, mano, mazo, apuesta, efectos) y emite acciones a traves de cabezas factorizadas op/carta/destino, junto con una cabeza de valor. En AnteZero-16M, la cabeza de valor usa HL-Gauss de 64 bins sobre el rango [-2, 78], adecuado para valores de puntuacion amplios; en AnteZero v0.2.0, la cabeza de valor es escalar y hay una tabla de efectos (`fx`) aprendida. Los tensores se han convertido a safetensors sin reentrenamiento, conservando nombres y valores (float32); en la conversion de v0.2.0 se omiten el critico de entrenamiento y el estado del optimizador.

No se documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF/DPO. Tampoco se describe el algoritmo de RL concreto (se infiere que hubo ajuste sobre simulador, dado el commit `4475dadcdebca50653143f1a6d8185f82c69ddc3` y la dependencia del simulador upstream). Los resultados reportados por los autores originales son: para AnteZero-16M, 3.604 victorias en 8.010 partidas a Gold Stake (44,99 %) en los 15 mazos, juego codicioso sin busqueda; para AnteZero v0.2.0, aproximadamente 94 % de victorias a White Stake y 12 % a Gold Stake en los 15 mazos sin busqueda, con hasta las 8 apuestas y unas 1.024 partidas por celda (122.880 partidas totales). Ninguno de estos resultados ha sido reproducido de forma independiente por Barlo.

## Capacidades

- Seleccion de acciones en partidas de Balatro (jugar cartas, descartar, comprar, elegir apuesta y mazo, usar consumibles) segun el esquema de accion del contrato correspondiente.
- Estimacion de valor del estado del juego mediante cabezas de valor (HL-Gauss de 64 bins en AnteZero-16M, valor escalar en AnteZero v0.2.0).
- Soporte de multiples mazos (15 mazos) y apuestas hasta Gold Stake (hasta 8 apuestas) segun los informes de los autores originales.
- Inferencia sin estado (`stateless`) en el caso de AnteZero v0.2.0 segun su contrato.
- No soporta tool calling ni function calling en el sentido de LLM.
- No soporta agentes conversacionales ni razonamiento multi-paso general.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto libre.
- Requiere el entorno y el esquema de observacion/accion de Barlo Client (minimo cliente 1.4.0 para v0.2.0); no se documenta uso fuera de Barlo Client.

## Casos de uso

- Ejecucion de demos de Balatro automatizadas en Barlo Client: cargar `antezero_v020/model.safetensors` con `model.json` y dejar que el cliente ejecute partidas jugando de forma codiciosa sin busqueda, usando el modelo como politica.
- Evaluacion comparativa de politicas de RL en Balatro: los archivos incluyen `eval.csv` (AnteZero-16M) y la tabla completa del autor para v0.2.0, lo que permite reproducir y comparar tasas de victoria entre ambos checkpoints en el mismo cliente.
- Investigacion de transferencia de politicas entre variantes: la pareja de modelos (entity-policy 6,3 M frente a modelo de 16M con embeddings de mazo/apuesta y HL-Gauss) permite estudiar como cambia el rendimiento al anadir estructura de estado.
- Integracion en pipelines de simulacion/benchmarking: el contrato `barlo-env-entity-v1` y el esquema de acciones factorizadas permiten conectar el modelo a entornos de simulacion propios compatibles con el formato de Barlo.
- Reproducibilidad de conversiones de formato: el repositorio sirve como referencia de como convertir un `model.pt` de AnteZero a safetensors con nombres de tensor y valores identicos, util para quienes quieran empaquetar checkpoints para Candle.
- Auditoria de mirrores atribuidos: los ficheros `ORIGINAL_MODEL_CARD.md`, `LICENSE` y `eval.csv` preservados permiten verificar procedencia, hashes SHA-256 y condiciones de licencia antes de reutilizar los pesos.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados por los autores originales, sobre un panel fijo reutilizado durante el desarrollo y no reproducidos de forma independiente por Barlo. No hay benchmarks tipo MMLU, HumanEval o GSM8K porque no es un modelo de lenguaje.

| Modelo | Tarea | Resultado reportado | Condiciones | Reproduccion independiente |
|---|---|---|---|---|
| AnteZero-16M | Victorias en Balatro | 3.604 / 8.010 partidas a Gold Stake (44,99 %) | 15 mazos, juego codicioso sin busqueda | No |
| AnteZero v0.2.0 | Victorias en Balatro | ~94 % White Stake; ~12 % Gold Stake | 15 mazos, sin busqueda, hasta 8 apuestas, ~1.024 partidas/celda (122.880 totales) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por tamano de parametros, AnteZero v0.2.0 (6,3 M en float32) ocupa unos 25 MB de pesos; AnteZero-16M (checkpoint de 65,8 MB en `model.pt`) ocupa del orden de decenas de MB. La VRAM real depende del runtime Candle del cliente y del estado del juego, no de los pesos.
- GPU recomendadas: no disponible; al ser modelos pequenos, cualquier GPU consumer moderna es mas que suficiente y probablemente tambien CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual segun el tamano de los pesos (menos de 100 MB), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: Barlo Client (runtime `candle-entity-v1` para v0.2.0 y `candle-policy-v2` para AnteZero-16M), minimo cliente 1.4.0 para v0.2.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnteZero v0.2.0 (en este repo) | 6.319.210 | Transformer entidad, d_model=256, 6 capas, 8 cabezas | no aplica | ~94 % White Stake / ~12 % Gold Stake | MIT (software upstream); pesos sin licencia declarada | Hugging Face (este repo) y release upstream en GitHub |
| AnteZero-16M (en este repo) | no disponible | Transformer, d_model=384, 8 capas, 12 cabezas, HL-Gauss 64 bins | no aplica | 44,99 % Gold Stake (3.604/8.010) | Pesos sin licencia declarada; software upstream MIT | Hugging Face (este repo y repo original happyPydog/AnteZero-16M) |
| Otros modelos para Balatro | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables fuera de las dos variantes de AnteZero aqui descritas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades conversacionales, de codigo, matematicas ni multilingues.
- Los resultados de victoria son reportados por los autores originales sobre un panel fijo y no han sido reproducidos de forma independiente; deben tratarse como cifras no verificadas.
- La licencia de los pesos no esta declarada (en particular para AnteZero-16M). Solo el software upstream AnteZero es MIT. Para cualquier uso mas alla de este espejo atribuido hay que contactar con el autor original.
- Este repositorio es una conversion de formato, no un entrenamiento; no se ha modificado ni afinado ningun modelo.
- Dependencia fuerte del contrato de Barlo Client (esquemas de observacion, accion y entorno v1; contratos `barlo-safetensors-v2` y `barlo-safetensors-v4`; cliente minimo 1.4.0 para v0.2.0). Fuera de ese entorno los pesos no son directamente utilizables.
- En la conversion de AnteZero v0.2.0 se omiten el critico de entrenamiento y el estado del optimizador, por lo que no sirve para continuar el entrenamiento tal cual.
- No hay informacion sobre sesgos, alucinacion ni rendimiento fuera de Balatro; no se debe extrapolar a otras tareas.
- El tamano del repositorio (0,2 GB) y los hashes SHA-256 de los checkpoints originales estan documentados, pero no hay garantia de mantenimiento futuro del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nickzltk/barlo-client-community
- Barlo Client (cliente): https://github.com/nickzltk/barlo-client
- AnteZero-16M original (happyPydog): https://huggingface.co/happyPydog/AnteZero-16M
- Repositorio upstream AnteZero (namecallfilter): https://github.com/namecallfilter/antezero
- Release AnteZero v0.2.0: https://github.com/namecallfilter/antezero/releases/tag/v0.2.0
- Commit upstream citado para AnteZero-16M: `4475dadcdebca50653143f1a6d8185f82c69ddc3`
- Commit upstream citado para v0.2.0: `426c6ba49ebedb106caec86c920c8f729513422c`
- Revision HF original de AnteZero-16M: `30900a45ddc06c585fd7f5d89e99231ff2ca7219`
