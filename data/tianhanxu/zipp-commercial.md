# tianhanxu/zipp-commercial

## Resumen
ZIPP-Commercial es un checkpoint de refinamiento de reconstrucciones 3D feed-forward que produce poses de camara y nubes de puntos dispersas con precision de pixel. Lo desarrollan Tianhan Xu y Tatsuya Harada, y se publica en Hugging Face bajo el identificador `tianhanxu/zipp-commercial`, dentro de la tuberia `image-to-3d`. No es un modelo generativo de texto ni un LLM, sino un modulo de vision por computador que se acopla a un backbone feed-forward de reconstruccion como VGGT-1B-Commercial.

El modelo parte de una reconstruccion inicial aproximada y la refina combinando estructura por movimiento (SfM), estimacion de poses de camara y ajuste de haces (bundle adjustment). Su relevancia practica reside en que mejora de forma muy marcada la precision de la pose frente al backbone base: en ETH3D, el AUC@1 pasa de 5,6 a 77,3, y en Texture-Poor SfM el AUC@3 pasa de 3,5 a 66,6. Esta variante "Commercial" existe para permitir uso comercial, ya que el checkpoint original se publica como `tianhanxu/zipp`.

La model card no aporta datos de arquitectura de red, numero de parametros ni longitud de contexto porque no aplica; el repo ocupa 0,0 GB en Hugging Face y el checkpoint se descarga en el primer uso. La licencia del checkpoint es MIT, pero depende de VGGT-1B-Commercial, que tiene su propia licencia y hay que solicitar acceso por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de refinamiento SfM/bundle adjustment sobre backbone feed-forward; inicializado con pesos VGG19-BN de torchvision) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D, no procesa texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagenes, salida de camaras y puntos 3D) |
| Licencia | MIT (checkpoint); VGGT-1B-Commercial tiene licencia propia |
| Formato de pesos | No disponible (libreria pytorch; checkpoint descargado desde Hugging Face en el primer uso) |

## Arquitectura y entrenamiento
ZIPP refina una reconstruccion 3D feed-forward hasta precision de pixel y devuelve camaras y puntos dispersos. La model card no detalla la topologia de la red ni el numero de parametros, pero indica que el checkpoint se inicializo con los pesos VGG19-BN de torchvision, lo que apunta a un componente de extraccion de caracteristicas basado en una CNN VGG-19. El modulo se acopla a un backend feed-forward compatible (en la documentacion se usa `vggt-1b-commercial`, y en el repositorio de codigo se menciona tambien VGGT y VGGT-Omega).

El entrenamiento se realizo sobre tres conjuntos de datos: BlendedMVS (CC BY 4.0), Hypersim (CC BY-SA 3.0) y TartanAir V2 (CC BY 4.0). No se especifican el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplica en este tipo de modelo). Los detalles metodologicos completos estan en el paper arXiv:2612.33552 y en el repositorio de codigo asociado.

## Capacidades
- Refinamiento de reconstrucciones 3D feed-forward hasta precision de pixel.
- Estimacion de poses de camara a partir de imagenes.
- Estructura por movimiento (SfM) y ajuste de haces (bundle adjustment).
- Salida de camaras y nubes de puntos dispersas.
- Reconstruccion 3D a partir de imagenes (tarea `image-to-3d`).
- Integracion con backends feed-forward externos como VGGT-1B-Commercial.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Reconstruccion 3D con licencia comercial: equipos que necesitan una tuberia SfM/bundle adjustment apta para uso comercial pueden emparejar ZIPP-Commercial con VGGT-1B-Commercial y evitar las restricciones de checkpoints de investigacion.
- Fotogrametria de escenas con poca textura: en Texture-Poor SfM el AUC@3 sube de 3,5 a 66,6 frente al backbone base, lo que hace al modelo adecuado para superficies lisas o repetitivas donde los metodos clasicos fallan.
- Escaneo 3D de interiores y arquitectura: entrenado parcialmente con Hypersim (escenas sinteticas interiores) y BlendedMVS, encaja en pipelines de reconstruccion de interiores para gemelos digitales.
- Refinamiento de poses para datasets de entrenamiento: el modelo puede refinar poses estimadas por un backbone feed-forward y servir para generar anotaciones de camara mas precisas en pipelines propios.
- Reconstruccion GPS-denied o aerea: el uso de TartanAir V2 (entornos sinteticos variados) y datos de drones lo hace util en inspeccion aerea o robotica donde no hay senal de posicionamiento.
- Restauracion de precision en reconstrucciones existentes: dado un modelo feed-forward ya integrado, basta anadir ZIPP-Commercial para elevar la precision de pose sin cambiar el backend (`--ff-backend vggt-1b-commercial`).
- Pipelines de fotogrametria con requisitos de licencia abierta: al ser MIT, se puede desplegar en productos comerciales siempre que se gestione por separado la licencia de VGGT-1B-Commercial.

## Benchmarks y rendimiento

Pose AUC (%) partiendo de VGGT-1B-Commercial:

| Conjunto / metrica | VGGT-1B-Commercial | + ZIPP | + ZIPP-Commercial |
|---|---|---|---|
| ETH3D, AUC@1 (`--hr`) | 5.6 | 77.4 | 77.3 |
| Texture-Poor SfM, AUC@3 | 3.5 | 68.4 | 66.6 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; depende del backend feed-forward (VGGT-1B-Commercial) y del tamano de las imagenes de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Dispositivos consumer: no se indica si cabe en GPU consumer; al depender de un backbone de 1B de parametros, el requisito real lo marca VGGT-1B-Commercial, no ZIPP-Commercial en si.
- Opciones de despliegue: ejecucion via `zipp` CLI del repositorio de codigo (`zipp images/ -o out/ --ckpt tianhanxu/zipp-commercial --ff-backend vggt-1b-commercial`), con autenticacion previa con `hf auth login`; no se documentan servidores de inferencia como vLLM, TGI u Ollama (no aplican por ser un modelo 3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Backend requerido | Resultado ETH3D AUC@1 | Resultado Texture-Poor AUC@3 |
|---|---|---|---|---|---|
| VGGT-1B-Commercial (solo) | Reconstruccion feed-forward | Propia (acceso bajo solicitud) | No aplica | 5.6 | 3.5 |
| ZIPP | Refinamiento 3D | No disponible en detalle | VGGT / VGGT-Omega | 77.4 (+ZIPP) | 68.4 (+ZIPP) |
| ZIPP-Commercial | Refinamiento 3D | MIT | VGGT-1B-Commercial | 77.3 | 66.6 |

No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias
- Dependencia obligatoria de VGGT-1B-Commercial: el checkpoint no funciona por si solo y hay que solicitar acceso a ese modelo, con su propia licencia distinta de MIT.
- Licencia: el checkpoint es MIT, pero es necesario revisar y respetar la licencia de VGGT-1B-Commercial y el archivo THIRD_PARTY.md del repositorio antes de uso comercial.
- Datos de entrenamiento con licencias heterogeneas: BlendedMVS y TartanAir V2 (CC BY 4.0) y Hypersim (CC BY-SA 3.0), con posibles obligaciones de atribucion o comparticion que conviene revisar.
- Rendimiento ligeramente inferior al ZIPP original en los benchmarks indicados (77.3 frente a 77.4 en ETH3D AUC@1; 66.6 frente a 68.4 en Texture-Poor SfM AUC@3).
- No hay informacion sobre sesgos, alucinacion, rango de uso, resolucion maxima de imagen o limitaciones de escena.
- Repo de 0,0 GB en Hugging Face: los pesos se descargan en el primer uso, por lo que no hay comprobaciones de integridad documentadas en la model card.
- Documentacion tecnica escasa: no se detallan arquitectura, parametros, hardware ni latencia, lo que dificulta estimar coste de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/tianhanxu/zipp-commercial
- Checkpoint ZIPP (original): https://huggingface.co/tianhanxu/zipp
- VGGT-1B-Commercial: https://huggingface.co/facebook/VGGT-1B-Commercial
- Paper: https://arxiv.org/abs/2612.33552
- Codigo: https://github.com/xth430/zipp
- Pagina del proyecto: https://xth430.github.io/zipp/
- Licencia de VGGT-1B-Commercial: https://huggingface.co/facebook/VGGT-1B-Commercial/blob/main/LICENSE
- Terceros: https://github.com/xth430/zipp/blob/main/THIRD_PARTY.md
