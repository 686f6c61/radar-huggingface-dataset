# Takeo140/discrete-complex-physical-ai

## Resumen

`Takeo140/discrete-complex-physical-ai` es un prototipo de núcleo de cómputo y estándar para IA física con pesos abiertos, desarrollado por el usuario Takeo140. No es un modelo neuronal entrenado convencional: propone una computación determinista basada en estados complejos discretos, rotación de fase y cuantización, ejecutada con aritmética entera sobre hardware clásico. El autor lo denomina también IA de computación cuántica discreta, aunque no emplea hardware cuántico.

El núcleo tiene 256 elementos de estado, 32 conexiones por elemento (8.192 en total) y 32 canales de entrada y salida. Cada conexión se codifica en un byte (1 bit de retardo, 3 bits de amplitud y 4 bits de fase), lo que da un payload de parámetros de 16.512 bytes. La actualización es fija a 1 tick por defecto, con múltiples ticks como extensión opcional.

Su relevancia actual es conceptual y arquitectónica: busca que control, comunicación y chip compartan un mismo símbolo complejo discreto alineado a potencias de dos, con operaciones de tabla, suma entera y cuantización. El rendimiento medido en un banco sintético está todavía en fase de prototipo y no alcanza al baseline de persistencia, por lo que debe evaluarse como propuesta de estándar y no como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo de cómputo discreto-complejo determinista (tabla de búsqueda + suma entera + cuantización); no es un transformer ni un modelo neuronal estándar |
| Parametros totales | Payload de 16.512 bytes (16.532 bytes de archivo); 8.192 conexiones de 1 byte |
| Parametros activos | No aplica (no es MoE); 265 conexiones efectivas por tick, aproximadamente el 3,2 % de las 8.192 nominales |
| Longitud de contexto | No disponible (ventana de 16 ticks en el benchmark sintético) |
| Tipos de cuantizacion | Cuantización entera nativa: fase de 16 niveles (4 bits), amplitud de 4 niveles (2 bits, incluido 0), 1 bit de retardo por conexión |
| Idiomas soportados | No disponible (modelo orientado a señales y control, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dcp` binario (16.532 bytes) y `.json` equivalente; encoder/decoder externo en `.npz` (580 float32, 2.320 bytes) |

## Arquitectura y entrenamiento

La arquitectura se define por un estado discreto-complejo de 256 elementos, cada uno conectado a 32 vecinos mediante pesos de 1 byte que combinan retardo, amplitud y fase. La actualización por defecto dura exactamente un tick; la extensión de múltiples ticks permite encadenar varios pasos, aunque en las mediciones no aportó mejora. El cuantizador es un procedimiento de decisión entero que evita `atan2` y raíces cuadradas, y en los límites de fase redondea hacia el número de fase creciente. Las conexiones y elementos con amplitud 0 contribuyen exactamente 0 y pueden omitirse, lo que en chip equivale a un apagado por `clock-gating`. El acumulador requiere 20 bits con signo o más (se recomienda 24) y prohíbe el desbordamiento circular.

El autor indica que el núcleo no es en sí un modelo de aprendizaje: los parámetros pueden obtenerse por aprendizaje o por métodos analíticos como mínimos cuadrados e identificación de sistemas. Las diferencias entre aplicaciones se absorben mediante parámetros de orden ajustados por integradores, fabricantes y sitios de control. No se han documentado composición de dataset, número de tokens ni uso de RLHF o DPO; el único entrenamiento descrito corresponde al banco sintético de cinco sistemas físicos (oscilador amortiguado, Duffing, Van der Pol, Lorenz-63 en xy y péndulo) con ventana de 16, semilla de entrenamiento 42 y semilla de test 999 sobre 11.500 ventanas de prueba.

## Capacidades

- Simulación determinista de sistemas físicos sintéticos mediante estados complejos discretos y actualización por ticks.
- Cuantización entera nativa sin funciones trigonométricas inversas ni raíces cuadradas en el cuantizador.
- Ejecución con aritmética de enteros, apta para implementaciones en lógica de celdas estándar o microcontroladores.
- Extensión opcional de múltiples ticks por paso (`step_multi`).
- Extensión opcional de tramas diferenciales para comunicar solo elementos cambiados (media de 8,7 elementos cambiados por tick).
- Comunicación de estado completo (192 bytes; trama de 205 bytes) o solo de fase (128 bytes).
- Medición de actividad como indicador indirecto de consumo energético.
- No soporta `transformers`, `pipeline()`, Inference API ni tool calling o agentes conversacionales.

## Casos de uso

- Control en lazo cerrado de sistemas dinámicos sintéticos: el núcleo reproduce modelos como osciladores o el sistema de Lorenz dentro de un bucle de control con actualización determinista de 1 tick y estado de 192 bytes.
- Identificación y modelado en sistemas embebidos: se pueden ajustar los parámetros por mínimos cuadrados o identificación de sistemas y ejecutar el núcleo con aritmética entera en microcontroladores sin unidad de coma flotante.
- Comunicación entre nodos de control: las tramas diferenciales (media de 29,5 bytes por tick) permiten reducir el ancho de banda en enlaces entre sensores, actuadores y controladores que comparten el símbolo discreto-complejo.
- Exploración de hardware de celdas estándar: la especificación está pensada para que la decodificación de fase y amplitud se traslade a lógica digital con apagado equivalente a `clock-gating` en conexiones de amplitud cero.
- Fusión de sensores y procesamiento de señales de 32 canales: el mapa de entrada de 32 canales y el mapa de salida de 32 canales permiten agregar señales discretizadas en un único tick determinista.
- Prototipado de estándares: el repositorio de referencia (DCP-SPEC-0.1) sirve para validar la interoperabilidad entre control, comunicación y chip antes de llevarlo a FPGA o silicio.
- Investigación reproducible: el banco sintético, los archivos de parámetros y los tests unitarios permiten comparar variantes de cuantización y número de ticks de forma determinista.

## Benchmarks y rendimiento

Banco sintético con cinco sistemas (oscilador amortiguado, Duffing, Van der Pol, Lorenz-63 xy y péndulo), ventana de 16, semilla de entrenamiento 42, semilla de test 999 y 11.500 ventanas de prueba. Métrica: RMSE normalizado. El encoder/decoder lineal externo (580 float32, 2.320 bytes) se cuenta aparte del núcleo.

| Metrica | Valor |
|---|---|
| RMSE de persistencia | 0,0153 |
| RMSE del modelo entero (1 tick por defecto) | 0,1141 |
| RMSE con multiples ticks (2 / 4 / 8) | 0,1147 / 0,1145 / 0,1146 (sin mejora) |
| Techo de extrapolacion lineal | aproximadamente 0,0021 |
| Surrogate continuo | aproximadamente 0,0073 |
| Conexiones efectivas | 265 por tick (aproximadamente 3,2 % de 8.192) |
| Elementos activos | 37,0 de 256 (amplitud 0 en el 85,6 %) |
| Nivel medio de amplitud | 0,192 |
| Comunicacion de estado | Estado completo 192 bytes (trama 205 bytes); solo fase 128 bytes |
| Trama diferencial (extension opcional) | Media de 29,5 bytes (8,7 elementos cambiados por tick) |
| Latencia en Python | Secuencial 1,40 ms por tick; vectorizado 0,287 ms por celda y tick (medida proxy, no latencia real de chip ni GPU) |
| Acotacion | 100.000 ticks con entrada aleatoria, amplitud maxima 3, sin fallos |

El autor declara explícitamente que el rendimiento está en fase de prototipo y no alcanza a la persistencia (RMSE entero de 0,1141 frente a 0,0153). Señala que el cuantizador de 6 bits y la entrada/salida estrecha de 32 canales son el cuello de botella, y que la extrapolación lineal del encoder/decoder externo tiene un techo de aproximadamente 0,0021 de RMSE.

## Requisitos de hardware

- VRAM estimada para inferencia: nula; el núcleo no usa aceleración en GPU y los pesos ocupan 16.532 bytes.
- Hardware de referencia: CPU con Python 3.9 o superior, sin dependencias externas.
- GPU recomendadas: no aplica; no se ha validado en GPU reales.
- Cabe en cualquier dispositivo: microcontroladores, FPGAs o celdas estándar son los destinos previstos, sin validación en silicio real.
- Opciones de despliegue: implementación de referencia en Python del repositorio de GitHub; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,40 ms por tick en ejecución secuencial y 0,287 ms por celda y tick en modo vectorizado, ambas medidas proxy en Python.
- Consumo energético: no medido en julios; se informa de la actividad como indicador indirecto.

## Comparativa con modelos similares

No disponible. La propuesta no tiene un equivalente publicado con el que comparar parámetros, contexto o rendimiento; se descarta la comparación con modelos de lenguaje o con circuitos neuronales cuantizados convencionales porque el autor no ofrece datos comparativos.

## Limitaciones y advertencias

- Es un prototipo: solo se ha evaluado en sistemas sintéticos, sin validación en sensores reales, robots reales, FPGAs, chips ni GPUs reales.
- El rendimiento medido no alcanza al baseline de persistencia (RMSE 0,1141 frente a 0,0153).
- El consumo energético en julios no se ha medido; la actividad es solo un indicador indirecto.
- La acotación observada durante 100.000 ticks no constituye una prueba de estabilidad; pueden aparecer oscilaciones y ciclos límite.
- Los múltiples ticks y las tramas diferenciales son extensiones opcionales, fuera de las garantías del estándar base o versión 1.
- Los parámetros del ejemplo (`params/example.dcp`) son de demostración y no tienen sentido para control real.
- El modelo no se ejecuta en `transformers`, `pipeline()` ni Inference API; requiere la implementación de referencia del repositorio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad ni soporte.
- No hay documentación sobre sesgos, idiomas ni comportamiento en dominios fuera del control físico y de señales.

## Enlaces

- Hugging Face: https://huggingface.co/Takeo140/discrete-complex-physical-ai
- Repositorio de código y especificación (DCP-SPEC-0.1, Draft): https://github.com/Takeo140/discrete-complex-physical-ai
- Paper: https://doi.org/10.5281/zenodo.25588531
- Release v0.1.0: https://github.com/Takeo140/discrete-complex-physical-ai/releases/tag/v0.1.0
