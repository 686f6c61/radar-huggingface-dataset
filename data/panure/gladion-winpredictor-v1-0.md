# Panure/gladion-winpredictor-v1.0

## Resumen

Gladion WinPredictor v1.0 es un transformer de pequeno tamano (1,04 millones de parametros) desarrollado por Panure que estima la probabilidad de que uno de dos equipos de Pokemon Showdown en formato Gen 9 OU (`gen9ou`) gane una batalla, asumiendo jugadores de igual rating. El modelo recibe como entrada dos equipos de 48 tokens cada uno (6 Pokemon con especie, objeto, habilidad, tipo Tera y 4 movimientos) y devuelve un logit que, pasado por una sigmoide, da la probabilidad de victoria del primer equipo.

Se construyo junto a Gladion TeamBuilder v1.0, del que hereda el encoder (en una version mas pequena), y se distribuye en formato ONNX en dos ficheros: un encoder que convierte un equipo en 6 vectores de 128 dimensiones y un comparador que toma dos equipos codificados y produce el logit. El propio autor advierte que la senal es debil: la precision es del 52,2% en batallas posteriores al entrenamiento y no supera de forma fiable a una moneda al aire, por lo que debe considerarse una curiosidad o una linea base a superar.

Su relevancia es metodologica: demuestra un pipeline completo de clasificacion tabular sobre datos de replays publicos, con separacion temporal de conjuntos (entrenamiento hasta septiembre de 2026, validacion en octubre, test en noviembre y diciembre) y una arquitectura simetrica donde el logit se define como f(equipo1, equipo2) - f(equipo2, equipo1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder compartido por ambos equipos (d_model 128, 4 capas, 4 cabezas, FFN x4) seguido de atencion entre equipos y una MLP pequena |
| Parametros totales | 1,04M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 48 tokens por equipo (6 Pokemon x 8 campos) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (entrada simbolica de vocabulario Pokemon, no texto libre) |
| Licencia | MIT |
| Formato de pesos | ONNX (`teambuilder_win_encoder.onnx` y `teambuilder_win_compare.onnx`, 4,3 MB en total) + `teambuilder_spec.json` |

## Arquitectura y entrenamiento

La red se compone de dos etapas. Primero, `teambuilder_win_encoder.onnx` procesa un equipo de 48 tokens int64 (posicion `pokemon * 8 + slot`, con slots en orden: especie, objeto, habilidad, tipo Tera y 4 movimientos) mediante un transformer encoder de 4 capas, 4 cabezas y dimension 128, compartido entre ambos equipos, y produce 6 vectores de 128 dimensiones (uno por Pokemon). Segundo, `teambuilder_win_compare.onnx` recibe los dos equipos codificados, aplica atencion entre ellos y una MLP pequena para emitir un logit. El modelo es simetrico por construccion: el logit se calcula como f(primero, segundo) - f(segundo, primero), de modo que intercambiar los equipos invierte exactamente las probabilidades.

El entrenamiento utilizo 136.845 batallas de replays publicos de `gen9ou` con rating 1500 o superior, de diciembre de 2025 a septiembre de 2026. Cada equipo se representa tal como se conocia antes de la batalla (las seis especies y lo revelado en batallas previas del mismo jugador con ese equipo); se excluye lo revelado durante la propia batalla para evitar fuga de informacion. La funcion de perdida es entropia cruzada binaria sobre el ganador, con el diferencial de rating como entrada solo durante el entrenamiento a modo de control. Se aplico un factor de descuento a la n-esima batalla de un jugador con el mismo equipo y en el 30% de las batallas solo se mostraron las especies. El entrenamiento consta de 5 epocas con AdamW, tasa de aprendizaje 3e-4 (un quinto para el encoder) y tamano de lote 256; se conservo la mejor epoca segun octubre de 2026.

## Capacidades

- Clasificacion tabular binaria: estima P(gana el primer equipo) a partir de dos equipos `gen9ou`.
- Codificacion de equipos: el encoder produce representaciones de 6 x 128 por equipo, reutilizables para comparar un equipo frente a muchos otros sin recodificarlo.
- Invariancia a permutaciones: el orden de los Pokemon y de los movimientos no afecta al resultado.
- Simetria exacta entre equipos: el intercambio de equipos invierte el logit.
- Manejo de campos desconocidos mediante el token `UNKNOWN` (0) para objeto, habilidad, Tera y movimientos; las especies deben ser conocidas.
- No realiza generacion de texto, vision, audio, tool calling ni razonamiento multi-paso: es un clasificador puro.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Linea base en experimentos de prediccion de batallas: sirve como referencia cuantitativa (log loss, accuracy y AUC) frente a la cual comparar modelos propios entrenados con los mismos replays.
- Evaluacion de equipos en herramientas de team building: dado un equipo candidato y un banco de equipos rivales, el modelo codifica el candidato una sola vez y lo compara contra muchos rivales para detectar arquetipos desfavorables, aunque con la precision limitada del modelo.
- Analisis de metajuego: agregando las probabilidades de un equipo frente a una muestra de equipos representativos del formato se obtiene un perfil de enfrentamientos util como senal exploratoria.
- Deteccion de desequilibrios en formatos personalizados: aplicado a equipos de un formato no estandar (siempre que se codifiquen los campos segun el vocabulario de `teambuilder_spec.json`), puede senalar conjuntos de reglas o especies dominantes.
- Integracion en pipelines de datos de replays: los dos ficheros ONNX se ejecutan en CPU con `onnxruntime` (unos 2,4 ms para dos equipos en un hilo), lo que permite puntuar miles de emparejamientos en segundos dentro de un proceso batch.
- Herramienta educativa sobre atribucion de informacion: al comparar predicciones con y sin campos conocidos (solo especies frente a equipo completo) se ilustra cuanta senal aporta cada campo.
- Filtrado de calidad de datos: puede usarse como indicador auxiliar para localizar replays anomalos (por ejemplo, victorias muy improbables segun el modelo) que merezcan revision manual.

## Benchmarks y rendimiento

Resultados medidos una vez sobre batallas de noviembre y diciembre de 2026, posteriores a todo el entrenamiento. Los intervalos de confianza del 95% se obtuvieron remuestreando jugadores.

| Conjunto y modelo | Log loss | Accuracy | AUC |
|---|---|---|---|
| **6.909 batallas (todas)** | | | |
| Moneda al aire | 0,6931 | 50,0% | 0,500 |
| Regresion logistica sobre especies | 0,6926 [0,6898; 0,6949] | 50,4% [48,5; 53,1] | 0,514 |
| WinPredictor | 0,6922 [0,6882; 0,6964] | 52,2% [51,0; 54,5] | 0,540 |
| **2.205 batallas entre jugadores ausentes del entrenamiento** | | | |
| Moneda al aire | 0,6931 | 50,0% | 0,500 |
| Regresion logistica sobre especies | 0,6923 [0,6905; 0,6956] | 50,1% [47,5; 52,7] | 0,518 |
| WinPredictor | 0,6950 [0,6869; 0,7025] | 51,5% [49,2; 55,2] | 0,528 |

En octubre de 2026 (7.103 batallas, conjunto usado para elegir la epoca): log loss 0,6905 [0,6873; 0,6940], accuracy 53,4% [52,3; 54,7], AUC 0,547.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo completo ocupa 4,3 MB en ONNX float32 y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU solo tendria sentido por procesamiento por lotes masivo.
- Cabe en cualquier GPU de consumo, e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) en Python; los dos grafos ONNX pueden cargarse en cualquier runtime compatible con ONNX (ONNX Runtime, TensorRT, etc.). No hay versiones GGUF ni soporte nativo en vLLM, Ollama o TGI, al no ser un modelo generativo.
- Latencia: aproximadamente 2,4 ms para dos equipos en un solo hilo de CPU por codificar y comparar; con lotes grandes el throughput escala linealmente.
- Throughput estimado: no disponible como cifra publicada; derivado de la latencia, del orden de centenares de comparaciones por segundo por hilo.

## Comparativa con modelos similares

No se conocen modelos publicos comparables de prediccion de victoria en Pokemon Showdown Gen 9 OU. La referencia mas cercana que reporta el propio autor es una regresion logistica sobre especies, incluida en la tabla de benchmarks:

| Modelo | Parametros | Contexto/entrada | Accuracy (test) | AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gladion WinPredictor v1.0 | 1,04M | 2 x 48 tokens simbolicos | 52,2% | 0,540 | MIT | Hugging Face (ONNX) |
| Regresion logistica sobre especies | no disponible | 12 especies | 50,4% | 0,514 | no aplica | linea base del autor |
| Moneda al aire | 0 | no aplica | 50,0% | 0,500 | no aplica | referencia |

## Limitaciones y advertencias

- La senal predictiva es debil: en batallas entre jugadores no vistos durante el entrenamiento el modelo no supera de forma fiable a una moneda al aire (accuracy 51,5%, AUC 0,528, log loss 0,6950, ligeramente peor que la moneda).
- Sesgo de seleccion en los datos: los jugadores guardan las batallas que les gustan, de modo que un equipo puede parecer fuerte por quien lo juega; el autor solo considera libres de este sesgo las batallas entre jugadores nuevos.
- No debe usarse para elegir equipos ni para apuestas o decisiones con consecuencias reales.
- Entrada restringida: las seis especies deben ser conocidas; los campos ausentes deben codificarse como `UNKNOWN` (0), nunca como `MASK`, porque la red no se entreno con ese token.
- Las habilidades deben dejarse como desconocidas en ambos equipos: los replays solo revelan algunas, lo que sesga la comparacion.
- El modelo solo cubre `gen9ou` en individuales; no es valido para otros formatos, dobles ni generaciones anteriores sin reentrenamiento.
- El repositorio de Hugging Face figura con 0 GB de tamano declarado y 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los ficheros al descargar.
- La licencia MIT permite uso comercial, pero el modelo depende de datos de replays publicos de Pokemon Showdown, cuyo uso debe atenerse a las condiciones del servicio de la plataforma.
- El vocabuario y el diseno de tokens dependen de `teambuilder_spec.json`, identico al de Gladion TeamBuilder v1.0; cambios en el formato del juego o en el vocabulario invalidarian las entradas.

## Enlaces

- Hugging Face: https://huggingface.co/Panure/gladion-winpredictor-v1.0
- Modelo hermano (TeamBuilder): https://huggingface.co/Panure/gladion-teambuilder-v1.0
- Codigo de entrenamiento y exportacion: https://github.com/SlimSeb/Elsa-Mina/tree/main/tools/teambuilder
- Documentacion del pipeline de replays: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/teambuilder/README.md
- Pokemon Showdown: https://pokemonshowdown.com
