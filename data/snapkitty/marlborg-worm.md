# Snapkitty/marlborg-worm

## Resumen

Marlborg-WORM es un proyecto de investigación publicado en Hugging Face bajo el identificador `Snapkitty/marlborg-worm`, desarrollado por el usuario Snapkitty. A pesar de su alojamiento en un repositorio de modelos, no se trata de un modelo de lenguaje ni de una red neuronal entrenada: la model card describe un motor de computación autoconsciente y automodificable ("self-modifying sovereign agent") que combina descripciones de circuitos cuánticos, especificación de hardware en Clash/Haskell, RTL en SystemVerilog/Verilog/BSV, verificación formal con Lean 4 y SymbiYosys, y una implementación física orientada a un ASIC de 7 nm (TSMC N7FFC).

El sistema gira en torno a un modelo de "estrés cognitivo" que mide la entropía computacional generada por cada operación y bloquea el acceso cuando se superan determinados umbrales. Incluye una cadena WORM (Write Once Read Many) con hashes SHA3-256, autenticación Ed25519, pruebas ZK-SNARK en Circom y contramedidas de canal lateral (WDDL, jitter engine). El repositorio tiene un tamaño de 0.0 GB, cero descargas y cero likes en el momento de la consulta.

Es relevante únicamente como artefacto de investigación en seguridad de hardware y sistemas automodificables; no debe confundirse con un modelo de IA generativa. No se dispone de información sobre arquitectura de red neuronal, parámetros, contexto ni datos de entrenamiento, por lo que las secciones técnicas de esta ficha reflejan esa ausencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; sistema de hardware/software automodificable (Q#/Circom/Lean 4, Clash/Haskell, SystemVerilog/BSV, Rust/C, Common Lisp/Janet) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-proprietary (licencia "other" con nombre propio) |
| Formato de pesos | no disponible (el repo contiene código fuente y artefactos de hardware, no pesos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal ni proceso de entrenamiento. La model card detalla una pila de capas de distinta naturaleza: descripciones cuánticas (Q#, Circom, Lean 4), especificación de hardware en Clash/Haskell, RTL sintetizable en SystemVerilog/Verilog/BSV, verificación formal con SVA y SymbiYosys, resistencia a canales laterales mediante WDDL y un jitter engine, implementación física con SDC/UPF/DRC para 7 nm, y runtime en Rust/C con una VM en Common Lisp y Janet. La corrección se aborda con pruebas en Lean 4.

El mecanismo central es un modelo de entropía cognitiva `H_cog = H_base + H_trunc + H_hash + H_marlborg`, con umbrales de 0.20 nats (límite seguro), 0.30 nats (aviso) y 0.40 nats (bloqueo crítico), y bloqueo permanente al alcanzar 440 reglas. El monitor de estrés reside en un dominio de alimentación siempre activo. No hay información sobre datasets, tokens de entrenamiento, RLHF ni DPO, porque no es un modelo entrenado.

## Capacidades

- No es un modelo de generación de texto, razonamiento, código, matemáticas ni visión en el sentido habitual de un LLM.
- Automodificación de reglas bajo restricciones: permite que unas reglas modifiquen otras y observa el coste computacional de cada cambio.
- Monitorización de estrés cognitivo en hardware con dominio siempre activo, resistente a glitching de reloj, colapso de alimentación e inyección de fallos de voltaje.
- Cadena WORM append-only con SHA3-256 para registro inmutable de operaciones y transiciones de estado.
- Autenticación con Ed25519 y pruebas ZK-SNARK (Circom) para el guardián de autenticación.
- Contramedidas de canal lateral: WDDL y jitter engine con 2^20 trazas DPA.
- Tolerancia a radiación mediante TMR y pseudo-ELT (300 krad TID).
- Verificación formal de propiedades: convergencia (contracción de distancia de traza α ≤ 1/2), cumplimiento de tiempo real (jitter de 150 ns frente a deadline de 1000 ns), ausencia de metaestabilidad, integridad de cadena e involución del paseo cuántico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido de un modelo de lenguaje.

## Casos de uso

- Investigación en seguridad de hardware: el diseño del monitor de estrés en dominio siempre activo sirve como caso de estudio para sistemas que deben resistir ataques físicos como glitching o inyección de fallos.
- Auditoría de sistemas automodificables: la cadena WORM permite reconstruir de forma inmutable cada cambio de regla, útil en entornos donde se exige trazabilidad total.
- Prototipado de ASIC de bajo consumo: los parámetros de 0.16 mm², 14.2 mW activos y 1.82 mW en reposo son referencia para diseños de monitorización de seguridad en 7 nm.
- Verificación formal de propiedades de tiempo real: las pruebas en Lean 4 y SVA pueden reutilizarse como plantilla para validar deadlines estrictos en lógica de control.
- Evaluación de contramedidas DPA: el jitter engine y WDDL documentados permiten estudiar resistencia a análisis de potencia en laboratorio.
- Docencia en sistemas de confianza: la separación en capas (cuántica, hardware, RTL, runtime, VM) es un material didáctico para explicar garantías de seguridad en profundidad.
- No se recomienda su uso como componente de producción en aplicaciones de IA, ya que no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de hardware y verificación formal (jitter de 150 ns, margen de 850 ns, 14.2 mW activos, 87.2 % de ahorro en reposo, TID > 300 krad, SEU < 1e-10 errores/bit/día), que no son comparables con benchmarks de modelos de IA como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica VRAM de inferencia: no es un modelo de lenguaje y no se publican pesos.
- Para compilar y ejecutar la VM se requieren SBCL (Common Lisp) y Janet, según las instrucciones de build de la model card.
- Para la parte de hardware se requiere Clash y Yosys; el flujo completo incluye SymbiYosys para verificación formal.
- El objetivo físico es un ASIC en TSMC N7FFC (7 nm FinFET), con tensión de núcleo de 0.72 V, IO de 1.8 V, frecuencia de 100 MHz y área de 0.16 mm².
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de inferencia.
- Latencia y throughput: solo se indica el jitter de 150 ns frente a un deadline de 1000 ns en la lógica de cumplimiento en tiempo real.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en el repositorio ni en la información proporcionada, y el artefacto no pertenece a la categoría de modelos de lenguaje, por lo que una comparación con LLMs de tamaño o tarea similar no sería significativa.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona ni responde a prompts; cualquier expectativa de uso como LLM es incorrecta.
- El repositorio tiene 0.0 GB, cero descargas y cero likes, lo que sugiere ausencia de validación por parte de la comunidad.
- La licencia es propietaria (`snapkitty-proprietary`), lo que restringe el uso comercial y la redistribución; debe consultarse el archivo LICENSE antes de cualquier uso.
- Las afirmaciones de la model card (tapeout en 7 nm, pruebas formales, resistencia a DPA) no están verificadas de forma independiente en la información disponible.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas porque no aplican a un modelo de lenguaje, pero tampoco se aporta evidencia de reproducibilidad de los resultados de hardware.
- El contenido de la model card incluye lenguaje promocional y afirmaciones de seguridad muy fuertes; debe tratarse con escepticismo hasta que exista revisión por pares o artefactos verificables.
- No hay información sobre mantenimiento, issues abiertos ni hoja de ruta del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/marlborg-worm
- Licencia: https://huggingface.co/Snapkitty/marlborg-worm/blob/main/LICENSE
- Repositorio GitHub citado en la model card: https://github.com/SNAPKITTYWEST/marlborg-worm
