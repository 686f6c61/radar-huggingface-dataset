# Supernova11c/Supernova-Photon-1-V5

## Resumen

Supernova TeraiLLM Photon-1 V5 es una herramienta de resolución de ecuaciones matemáticas y científicas publicada por el desarrollador independiente Supernova11c bajo la licencia propietaria "supernova-horizon". A pesar de estar alojada en Hugging Face con la etiqueta `moe`, la propia model card aclara que no se trata de un modelo de lenguaje: no genera texto, no tiene modelos preentrenados y su núcleo aritmético es una implementación en Python. El checkpoint almacenado únicamente contiene metadatos y un parámetro de calibración escalar.

El sistema cubre seis ecuaciones físicas (Einstein, velocidad, densidad, Newton, trabajo y potencia) con tres direcciones de resolución cada una, sumando 18 modos de resolución. Incluye selección automática de ecuación, reconocimiento de variables, conversión de unidades SI, validación de compatibilidad de unidades y rechazo de entradas inválidas.

Su relevancia es limitada para el ecosistema de IA open source: el repositorio ocupa 0.0 GB, no contiene pesos de red neuronal y las capacidades descritas son las de una librería determinista de física, no las de un modelo generativo. Resulta útil como utilidad de cálculo con validación de unidades, pero no debe evaluarse como un LLM ni como un modelo MoE en el sentido habitual del término.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Solucionador matemático multi-ecuación (núcleo Python exacto, no red neuronal) |
| Parametros totales | 1 parámetro entrenable (calibración escalar); sin pesos de red neuronal |
| Parametros activos | no disponible (la etiqueta MoE no se corresponde con una arquitectura MoE real) |
| Longitud de contexto | no disponible (no aplica, no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | supernova-horizon (propietaria, ver LICENSE) |
| Formato de pesos | PyTorch checkpoint (`photon1_v5.pt`) con metadatos y calibración |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un MoE en el sentido convencional. La model card describe un "solucionador matemático multi-ecuación" con 6 ecuaciones y 18 direcciones de resolución, implementado sobre un núcleo Python exacto. El único parámetro entrenable pertenece al componente de calibración escalar; el checkpoint `photon1_v5.pt` almacena metadatos y dicha calibración, mientras que la aritmética la ejecuta la implementación Python del paquete `supernova-photon`.

No se documenta ningún proceso de entrenamiento con corpus de texto, tokens, RLHF ni DPO. Los benchmarks reportados (18.000/18.000 en dirección y enrutamiento automático, 11/11 en entradas inválidas, 6/6 en conversión de unidades, 7/7 en pruebas funcionales, error relativo medio de 8.57e-16 %) son pruebas sintéticas de desarrollo, tal y como reconoce el propio autor, y no una certificación científica independiente.

## Capacidades

- Resolución de seis ecuaciones físicas: E = mc², v = d/t, ρ = m/V, F = ma, W = Fd y P = W/t.
- Tres direcciones de resolución por ecuación (18 en total), despejando cada variable.
- Selección automática de la ecuación a partir de la consulta.
- Reconocimiento de variables en la entrada.
- Conversión de unidades SI.
- Validación de compatibilidad de unidades.
- Rechazo de entradas inválidas.
- Comprobación de consistencia numérica.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Cálculo de energía relativista en docencia: dado un valor de masa, el sistema devuelve E = mc² con unidades SI validadas, útil para ejercicios de física introductoria.
- Resolución de problemas de cinemática: a partir de distancia y tiempo, calcula velocidad, o despeja cualquiera de las tres variables según la entrada.
- Cálculo de densidad de materiales: con masa y volumen en unidades compatibles, obtiene ρ y rechaza combinaciones incoherentes (por ejemplo, gramos con litros sin conversión).
- Segunda ley de Newton en laboratorio: obtención de fuerza, masa o aceleración con validación de unidades, integrable en scripts de prácticas.
- Cálculo de trabajo y potencia en ingeniería básica: resuelve W = Fd y P = W/t encadenando resultados con conversión de unidades.
- Validación de pipelines de cálculo: el rechazo de entradas inválidas y la comprobación de consistencia permiten usarlo como capa de verificación en scripts de simulación sencillos.
- Automatización de hojas de cálculo físicas: la selección automática de ecuación y el enrutamiento permiten procesar lotes de problemas estandarizados sin intervención manual.

## Benchmarks y rendimiento

Los únicos datos disponibles son las pruebas sintéticas de desarrollo reportadas por el autor, que no son comparables con benchmarks estándar de LLM (MMLU, HumanEval, GSM8K).

| Prueba | Resultado |
|---|---|
| Benchmark de direcciones | 18.000/18.000 |
| Enrutamiento automático | 18.000/18.000 |
| Pruebas de entrada inválida | 11/11 |
| Pruebas de conversión de unidades | 6/6 |
| Pruebas funcionales | 7/7 |
| Error relativo medio reportado | 8.57e-16 % |

No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el sistema no ejecuta inferencia de red neuronal y el checkpoint es de tamaño despreciable (repo de 0.0 GB).
- GPU recomendadas: no aplica; el cálculo lo realiza Python en CPU.
- Cabe en cualquier equipo con Python instalado; no requiere GPU de consumo.
- Despliegue: instalación del paquete `supernova-photon` vía pip; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser aritmética determinista en Python, la latencia vendrá dominada por el intérprete y no por hardware especializado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (solucionadores deterministas de ecuaciones físicas empaquetados como checkpoints de Hugging Face), ni alternativas de IA open source con las que establecer una comparación significativa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no procesa lenguaje natural más allá del reconocimiento de variables.
- La etiqueta `moe` de Hugging Face no refleja una arquitectura MoE real; puede inducir a error en búsquedas y filtros.
- Cobertura limitada a seis ecuaciones y 18 direcciones; no admite ecuaciones fuera de ese conjunto.
- Solo soporta inglés como idioma declarado.
- Los benchmarks son sintéticos y autoinformados; no hay validación independiente.
- Licencia propietaria "supernova-horizon": es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source reconocida.
- Riesgo de confusión en producción si se integra esperando capacidades de LLM; debe tratarse como una librería de cálculo.
- El proyecto tiene 78 descargas y 0 likes, sin pipeline declarado ni comunidad de validación; madurez y mantenimiento inciertos.
- El autor reconoce que la aritmética la realiza la implementación Python y no el checkpoint, por lo que el valor del artefacto subido a Hugging Face es principalmente de metadatos y calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-Photon-1-V5
- Contacto del autor indicado en la model card: Supernova11c.np@gmail.com
- Paquete de instalación: `pip install supernova-photon` (índice PyPI, sin URL directa en la información disponible)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
