# pavanmanishd/Qwen3-4B-game-regression-tester-lora

## Resumen

Qwen3-4B game regression tester es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por pavanmanishd, que resuelve una tarea muy concreta: dado un mapa de un juego de tiles y dos versiones de sus reglas que difieren en una mecanica, el modelo genera la secuencia de teclas mas corta que gana bajo exactamente una de las dos versiones, o responde `none` cuando ninguna secuencia dentro del limite de movimientos distingue ambos builds. La respuesta, al reproducirse en el simulador bajo ambas versiones, se convierte en un test de regresion para el parche.

El modelo se entrena con Halo, el framework de White Circle, para la competicion Halo (track `ft-hf`). Su interes radica en que todas las etiquetas del dataset provienen de una busqueda en anchura exacta sobre ambos builds simultaneamente, y cada respuesta se puntua reproduciendola en el simulador, sin intervencion de ningun modelo en la generacion ni en la evaluacion de los datos. Es, por tanto, un caso de estudio de destilacion de un solucionador formal en un modelo de 4.000 millones de parametros.

El adaptador ocupa 0,3 GB, se distribuye bajo licencia Apache 2.0 y esta pensado para un dominio deliberadamente pequeno y completamente especificado: un simulador de juego de tiles. No es un modelo de proposito general, sino un componente especializado para pipelines de test de regresion en desarrollo de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre todas las proyecciones de atencion y MLP |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento a 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r64 / alpha 128 |
| Dataset de entrenamiento | pavanmanishd/game-regression-tests (8.000 filas) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128 en todas las proyecciones de atencion y MLP, entrenado con Halo SFT durante dos epocas, con learning rate 1e-4, secuencias de 2.048 tokens, calculo de perdida solo sobre las completaciones y semilla 42. El entrenamiento completo son 500 pasos en una unica H100, con un tiempo de 1.003 segundos.

El dataset contiene 8.000 filas: 4.000 items con testigo (secuencia que distingue los builds) y 4.000 items `none`, cubriendo diez combinaciones de mecanicas y cuatro topologias de mapa. La innovacion clave esta en la generacion de datos: cada etiqueta se obtiene mediante busqueda en anchura exacta sobre ambos builds a la vez, y cada respuesta se valida reproduciendola en el simulador. No hay modelo generador ni evaluador en el pipeline de datos, lo que elimina el sesgo de auto-puntuacion habitual en datasets sinteticos. La evaluacion usa combinaciones de mecanicas reservadas y una topologia de mapa (espiral) nunca vista en entrenamiento.

## Capacidades

- Generacion de secuencias de teclas (witness) que distinguen dos builds de reglas de un juego de tiles.
- Deteccion de ausencia de distincion: responde `none` cuando ninguna secuencia dentro del limite de movimientos diferencia los builds.
- Razonamiento multi-paso sobre el estado del simulador: planificacion de una secuencia que explota una mecanica concreta.
- Generalizacion a topologias de mapa no vistas en entrenamiento (0,66 de precision de testigo en la topologia espiral).
- Generalizacion a combinaciones de mecanicas reservadas para evaluacion.
- Salida en formato estricto (0 errores de formato en la evaluacion reportada).
- Soporte de tool calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Test de regresion automatizado en desarrollo de videojuegos: dado un parche que modifica una mecanica, el modelo genera la secuencia de entradas que se comporta de forma distinta entre la version anterior y la nueva; al reproducirla en el simulador se obtiene un test de regresion concreto y reproducible.
- Generacion de casos de prueba en pipelines de CI: la salida del modelo (secuencia de teclas o `none`) puede integrarse como artefacto de test en un pipeline que ejecute el simulador bajo ambos builds y marque el build como fallido si el comportamiento no coincide.
- Priorizacion de parches arriesgados: si el modelo devuelve `none` con alta confianza, el equipo puede inferir que el cambio de mecanica no altera el resultado jugable dentro del limite de movimientos, reduciendo la revision manual.
- Analisis de cobertura de mecanicas: la precision por mecanica (objetivos 0,92, hielo 0,90, peligros 0,69, llaves 0,49, bloques 0,31, puentes 0,31) permite identificar que areas del diseno necesitan tests adicionales o revision manual.
- Investigacion en destilacion de solucionadores formales: el adaptador sirve como caso de estudio de cuanto de un solucionador exacto (busqueda en anchura) puede destilarse en un modelo de 4B con LoRA, y donde falla (mecanicas con multiples objetos interactuando).
- Generacion de datos de evaluacion para otros agentes: las secuencias generadas pueden reutilizarse como banco de pruebas para agentes de planificacion en entornos de tiles, ya que cada item tiene una etiqueta certificada por el simulador.
- Prototipado de asistentes de diseno de niveles: el modelo puede sugerir secuencias que exponen diferencias de comportamiento entre variantes de reglas, ayudando a los disenadores a razonar sobre el impacto de un cambio.

## Benchmarks y rendimiento

Evaluacion con tres semillas de 100 items con testigo y 100 items `none` cada una, generadas de nuevo, decodificacion greedy, combinaciones de mecanicas reservadas y topologia espiral no vista en entrenamiento.

| Respondedor | Precision testigo | Precision `none` | Puntuacion |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 base | 0,000 | 0,000 | 0,000 |
| Este adaptador | 0,600 | 0,957 | 0,778 (0,775 / 0,750 / 0,810) |
| Siempre `none` | 0,000 | 1,000 | 0,500 |
| Busqueda aleatoria, 128 intentos | 0,200 | 1,000 | 0,600 |
| Solucionador exacto (reglas formales) | 1,000 | 1,000 | 1,000 |

Precision de testigo por mecanica modificada: objetivos 0,92; hielo 0,90; peligros 0,69; llaves 0,49; bloques 0,31; puentes 0,31. En la topologia espiral no vista: 0,66. Los testigos validos estan en promedio 0,07 movimientos por encima del optimo. Errores de formato: 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 4.000 millones de parametros en FP16 requiere aproximadamente 8 GB de VRAM solo para los pesos, mas el coste de KV cache y activaciones; el adaptador LoRA anade 0,3 GB.
- GPU recomendadas: el entrenamiento se realizo en una unica H100 (500 pasos, 1.003 s). Para inferencia, una GPU con al menos 16 GB de VRAM es un punto de partida razonable para FP16.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas (RTX 4090, RTX 4080) en FP16; con cuantizacion de 8 bits o 4 bits cabria en GPUs de 8-12 GB, aunque no se han publicado datos de cuantizacion para este adaptador.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con la libreria `peft` de Hugging Face; tambien puede servirse con vLLM o TGI si estos soportan adaptadores LoRA (no confirmado en la informacion disponible). El script de evaluacion oficial usa `competition/game/eval.py` de la rama de submission de Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada: se trata de un adaptador especializado en una tarea de dominio muy concreto (test de regresion en un simulador de juego de tiles), sin equivalentes publicos identificados. La comparativa mas relevante es contra el modelo base y contra metodos no neuronales, incluida en la tabla de benchmarks:

| Alternativa | Precision testigo | Precision `none` | Puntuacion | Licencia |
|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA) | 0,600 | 0,957 | 0,778 | Apache 2.0 |
| Qwen3-4B-Instruct-2507 base | 0,000 | 0,000 | 0,000 | Apache 2.0 |
| Busqueda aleatoria (128 intentos) | 0,200 | 1,000 | 0,600 | no aplica |
| Solucionador exacto | 1,000 | 1,000 | 1,000 | no aplica |

## Limitaciones y advertencias

- Precision de testigo baja en mecanicas que requieren varios objetos interactuando: bloques (0,31) y puentes (0,31), frente a objetivos (0,92) o hielo (0,90). En estos casos el modelo falla con frecuencia en encontrar la secuencia que distingue los builds.
- Las etiquetas `none` estan certificadas hasta el limite de movimientos del item, no de forma global: el modelo puede responder `none` correctamente dentro del limite y aun existir una secuencia mas larga que distinga los builds.
- El dominio es un simulador de juego de tiles deliberadamente pequeno y completamente especificado; juegos reales requieren escribir sus propias reglas formales antes de poder usar el modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la evaluacion reporta 0 errores de formato, pero no se detalla el comportamiento fuera de distribucion.
- Limitaciones de contexto o idioma: no disponibles; el entrenamiento usa secuencias de 2.048 tokens y no se especifican los idiomas cubiertos.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificacion, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- Para produccion: el adaptador tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa independiente; conviene reproducir la evaluacion con el script oficial antes de integrarlo en un pipeline critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavanmanishd/Qwen3-4B-game-regression-tester-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/pavanmanishd/game-regression-tests
- Framework Halo: https://github.com/whitecircle/halo
