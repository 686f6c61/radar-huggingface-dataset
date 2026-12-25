# Sasa0223/JPConverter-Conv-V0.01-Preview

## Resumen

JPConverter-Conv-V0.01-Preview es un modelo de lenguaje compacto desarrollado por Sasa0223, diseñado específicamente como motor de conversión para teclados de entrada japoneses (IME). Con aproximadamente 39,1 millones de parámetros, el modelo transforma lecturas en katakana en texto japonés con kanji correcto, incorporando contexto izquierdo (el texto que precede al cursor) y, opcionalmente, candidatos de conversión previos para tareas de reconversión o corrección.

La arquitectura se aleja del transformer estándar: integra memoria de N-gramas (Engrams), componentes de convolución local y un mecanismo de conexión residual de atención entre capas, con un bucle de seis bloques internos que equivale funcionalmente a un modelo de 12 capas. Su prompt utiliza un formato estructurado basado en caracteres con tokens especiales que delimitan secciones (contexto izquierdo, hipótesis, entrada y salida), incluyendo hasta 16 ranuras para diccionarios de usuario y nombres propios.

El modelo es relevante para desarrolladores que trabajen en IMEs personalizados y procesamiento de japonés en el borde, ya que ofrece un motor de conversión ligero y con licencia MIT. Sin embargo, su uso requiere modificar el motor de inferencia: no funciona con runtimes estándar como llama.cpp por defecto, dado que necesita soporte para IDs de segmento, Engrams y arquitectura de transformer con bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con memoria N-grama (Engrams), convolucion local, conexion residual de atencion entre capas y bucle de 6 bloques (equivalente a 12 capas) |
| Parametros totales | 39.147.466 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en formato GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (tamano del repositorio: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura personalizada que combina tres componentes principales: memoria de N-gramas (Engrams), convoluciones locales para capturar dependencias de caracteres cercanos, y una conexion residual de atencion entre capas. El flujo de computo pasa por seis bloques internos en bucle, lo que le permite operar como un modelo de 12 capas con un numero menor de parametros unicos.

Ademas de la secuencia de IDs de tokens, el modelo incorpora IDs de segmento (HEAD, LCTX, HYP, IN, OUT) en la capa de embedding, lo que indica a que seccion pertenece cada posicion. El segmento de entrada admite entrada "soft-key": hasta tres candidatos de ID de caracter por caracter, combinados mediante sintesis ponderada, lo que permite corregir errores de tecleo o entrada flick. El vocabulario incluye tokens reservados adicionales como `<var>` (ID 8), `<cond:profile>` a `<cond:preference>` (IDs 13-16) y `<score>` (ID 41). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conversion de lecturas en katakana (y hiragana, convertido a katakana) a texto japones con kanji.
- Conversion con contexto izquierdo: utiliza el texto inmediatamente anterior al cursor para desambiguar la conversion.
- Reconversion o correccion: acepta candidatos previos en el segmento de hipotesis (`<hyp>`).
- Conversion en vivo (prefijo) durante la entrada en curso mediante el token `<reserved_2>`.
- Conversion estandar al finalizar la entrada mediante el token `<reserved_3>`.
- Diccionario de usuario con hasta 16 entradas (`<ent>` con ranuras `⟨E1⟩`-`⟨E16⟩`), incluyendo lecturas, sinonimos, frases de ejemplo y etiquetas de categoria (producto, empresa, nombre personal, lugar, obra, servicio, termino tecnico, otro).
- Entrada soft-key con hasta tres candidatos de caracter por posicion, con sintesis ponderada para corregir errores de tecleo.
- Generacion autoregresiva a partir del marcador `<out>` hasta el token de fin de secuencia `</s>`.

## Casos de uso

- Teclados de entrada japoneses (IME) personalizados: el modelo actua como motor de conversion en el momento de la entrada, eligiendo kanji correctos a partir de la lectura en katakana y el contexto izquierdo. Su tamano de 39 millones de parametros permite integrarlo en aplicaciones de escritorio o moviles.
- Conversion en vivo durante la escritura: con el token `<reserved_2>`, el IME puede mostrar candidatos de prefijo mientras el usuario sigue tecleando, proporcionando una experiencia de conversion anticipada.
- Reconversion de texto: el segmento `<hyp>` permite pasar candidatos previos al modelo para que corrija o refine una conversion existente, util en editores de texto que ofrecen "reconvertir" una seleccion.
- Integracion de diccionarios de usuario y nombres propios: las 16 ranuras `<ent>` con categorias permiten registrar terminos especializados (nombres tecnicos, marcas, lugares) para que el IME los produzca correctamente, algo esencial en contextos profesionales.
- Correccion de errores de tecleo flick: la entrada soft-key con tres candidatos por caracter permite que el modelo reconstruya la lectura correcta aunque el usuario haya cometido errores en la introduccion.
- Prototipado de investigacion en IME y procesamiento de japones: la licencia MIT y el formato GGUF facilitan la experimentacion academica con arquitecturas de bucle y Engrams en tareas de conversion, siempre que se implementen las extensiones de inferencia necesarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 39,1 millones de parametros, el modelo ocupa aproximadamente 0,16 GB en FP32, 0,08 GB en FP16/BF16 y entre 0,02 y 0,05 GB en cuantizaciones de 4 a 8 bits. El repositorio en GGUF ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; el modelo cabe incluso en CPU y en dispositivos de borde. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: el autor advierte que el modelo no funciona en motores de inferencia estandar como llama.cpp por defecto. Requiere una implementacion personalizada que soporte IDs de segmento, Engrams y arquitectura de transformer con bucle. La referencia es el repositorio JpKeyboard.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JPConverter-Conv-V0.01-Preview | 39,1 M | No disponible | Conversion IME japones | MIT | Hugging Face (GGUF) |
| Alternativas de IME japones (p. ej. modelos basados en transformers estandar) | No disponible | No disponible | Conversion IME | Variable | No disponible en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria de motores de conversion para IME japones es nicho y no se han encontrado referencias directas con las que contrastar parametros o rendimiento.

## Limitaciones y advertencias

- No funciona con motores de inferencia estandar (llama.cpp por defecto, vLLM, TGI, Ollama) sin modificaciones: requiere soporte para IDs de segmento, Engrams y arquitectura de bucle. Esto limita su adopcion inmediata.
- El modelo esta especializado unicamente en japonés y en la tarea de conversion IME; no es un modelo de proposito general.
- Riesgo de alucinacion en conversiones fuera de dominio o con lecturas ambiguas; no se han publicado evaluaciones de precision.
- No se dispone de datos sobre sesgos, comportamiento con vocabulario tecnico o nombres propios no registrados, ni sobre el numero de tokens de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero la implementacion personalizada del motor de inferencia corre a cargo del usuario.
- La version es "V0.01-Preview", lo que sugiere un estado temprano de desarrollo sin garantias de estabilidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso con contextos izquierdos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasa0223/JPConverter-Conv-V0.01-Preview
- Repositorio de referencia para la implementacion del motor: https://github.com/kikiririkakabubuoobabakeke/JpKeyboard
- Contacto del autor en X: https://x.com/Sasa__0223
